from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class Installation(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.repo = Path(scratch.name).resolve()
        source = Path(__file__).resolve().parents[2]
        shutil.copy(source / "beestack.py", self.repo)
        shutil.copytree(source / "skills", self.repo / "skills")
        self.root = self.repo / "profile"
        self.root.mkdir()
        self.bee = self.root / ".agents/skills/bee"
        self.git("init", "-q")
        self.commit()

    def git(self, *args):
        subprocess.check_call(["git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                               "-c", "commit.gpgsign=false", *args], cwd=self.repo)

    def commit(self):
        self.git("add", "skills")
        self.git("commit", "-qm", "fixture")

    def cli(self, action, *args, host="both", ok=True):
        result = subprocess.run([sys.executable, self.repo / "beestack.py", action,
                                 "--root", self.root, "--host", host, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if ok else 1, result.stderr)
        return result.stderr

    def test_update_and_rollback(self):
        self.cli("install")
        old = self.bee.resolve(strict=True)
        self.assertTrue((old.parent / "prose/SKILL.md").is_file())
        self.assertFalse((self.bee.parent / "create-verifier").exists())
        (self.repo / "skills/bee/SKILL.md").write_text("new")
        self.cli("doctor")
        self.commit()
        self.cli("install", ok=False)
        self.cli("update", host="claude")
        self.assertIn("codex", self.cli("doctor", ok=False))
        self.assertEqual(old, self.bee.resolve())
        self.cli("update")
        self.cli("doctor")
        self.assertEqual((self.bee / "SKILL.md").read_text(), "new")
        self.cli("update", "--ref", "HEAD~")
        self.assertEqual(old, self.bee.resolve())

    def test_preflight(self):
        other = self.root / ".claude/skills/prose"
        other.parent.mkdir(parents=True)
        other.symlink_to("unrelated")
        self.assertIn("Unmanaged", self.cli("update", ok=False))
        self.assertFalse(self.bee.is_symlink())
        self.assertEqual(str(other.readlink()), "unrelated")
        other.unlink()
        other.mkdir()
        self.cli("install", ok=False)
        self.assertTrue(other.is_dir())

    def test_drift(self):
        self.cli("install")
        self.bee.unlink()
        self.assertIn("Missing", self.cli("doctor", ok=False))
        self.cli("update")
        (self.bee / "SKILL.md").write_text("local")
        self.assertIn("modified", self.cli("doctor", ok=False))
        self.cli("update", ok=False)

    def test_doctor_does_not_fetch_missing_objects(self):
        self.cli("install")
        self.git("config", "uploadpack.allowFilter", "true")
        clone = self.repo / "partial"
        self.git("clone", "-q", "--filter=blob:none", "--no-checkout",
                 self.repo.as_uri(), clone)
        shutil.copy(self.repo / "beestack.py", clone)
        self.repo = clone
        packs = clone / ".git/objects/pack"
        before = set(packs.iterdir())
        self.cli("doctor", ok=False)
        self.assertEqual(before, set(packs.iterdir()))

    def test_local_replacement_cannot_redefine_pin(self):
        source = self.repo / "skills/bee/SKILL.md"
        original = source.read_bytes()
        source.write_text("replacement")
        self.commit()
        self.git("replace", "HEAD~", "HEAD")
        self.cli("install", "--ref", "HEAD~")
        self.assertEqual((self.bee / "SKILL.md").read_bytes(), original)
        self.cli("doctor", "--ref", "HEAD~")

    def test_changed_active_snapshot(self):
        self.cli("install")
        original = self.bee.resolve()
        (self.bee / "SKILL.md").write_text("local")
        (self.repo / "skills/bee/SKILL.md").write_text("new")
        self.commit()
        for command in ("doctor", "update"):
            self.assertIn("modified", self.cli(command, ok=False))
        self.assertEqual(original, self.bee.resolve())

    def test_obsolete_managed_link(self):
        extra = self.repo / "skills/extra"
        extra.mkdir()
        (extra / "SKILL.md").write_text("optional")
        self.commit()
        self.cli("install")
        for command in ("doctor", "update"):
            error = self.cli(command, "--ref", "HEAD~", ok=False)
            self.assertIn("Obsolete managed link", error)
        self.assertTrue((self.bee.parent / "extra").is_dir())

    def test_incomplete_source(self):
        (self.repo / "skills/prose/SKILL.md").unlink()
        self.commit()
        self.assertIn("prose", self.cli("install", ok=False))
        self.assertFalse(self.bee.is_symlink())
