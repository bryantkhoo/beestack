"""Pin a full BeeStack installation to a local Git revision."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

REPO = Path(__file__).resolve().parent
HOSTS = {"codex": ".agents", "claude": ".claude"}
REQUIRED = set("""
architect bee deep-modules domain-modelling eval forage journal poke-holes
pollinate prose prove-it-works record-decision review simplicity slice swarm
technical-writing
""".split())


def git(*args):
    # Older Git versions may ignore GIT_NO_LAZY_FETCH. Deny transports too.
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
    return subprocess.check_output(["git", "--no-replace-objects", "-C", REPO, *args], env=env)


def release(ref):
    sha = git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
    files = {}
    for entry in git("ls-tree", "-rz", sha, "skills").split(b"\0"):
        if not entry:
            continue
        info, raw = entry.split(b"\t", 1)
        mode, kind, oid = info.split()
        path = Path(raw.decode())
        if mode not in (b"100644", b"100755") or path.parts[0] != "skills" or ".." in path.parts:
            raise ValueError(f"Unsupported release entry {path}")
        files[path] = git("cat-file", "blob", oid.decode())
    names = {p.parent.name for p in files if len(p.parts) == 3 and p.name == "SKILL.md"}
    names.discard("create-verifier")
    if REQUIRED - names:
        raise ValueError(f"Missing skills {sorted(REQUIRED - names)}")
    for path, data in files.items():
        if path.suffix == ".md":
            for link in re.findall(r"\]\(([^)#]+)", data.decode()):
                if "://" not in link and Path(os.path.normpath(path.parent / link)) not in files:
                    raise ValueError(f"Missing dependency {link} in {path}")
    return sha, files, sorted(names)


def exists(path):
    return path.is_symlink() or path.exists()


def validate_tree(folder, files):
    seen = set()
    for entry in folder.rglob("*"):
        rel = entry.relative_to(folder)
        if entry.is_symlink():
            raise ValueError(f"Unexpected link {entry}")
        if entry.is_dir():
            continue
        if rel not in files or not entry.is_file() or entry.read_bytes() != files[rel]:
            raise ValueError(f"Unexpected or modified file {entry}")
        seen.add(rel)
    if seen != files.keys():
        raise ValueError(f"Missing files in {folder}: {sorted(files.keys() - seen)}")


def manage(action, root, host, ref):
    sha, files, names = release(ref)
    root = root.resolve(strict=True)
    store = root / ".beestack"
    snapshot = store / sha
    print(f"Requested {sha}")
    if store.is_symlink() or snapshot.is_symlink():
        raise ValueError("Refusing redirected snapshot directory")
    if exists(snapshot):
        validate_tree(snapshot, files)
    elif action == "doctor":
        print("Requested snapshot absent")

    problems, missing, switches = [], [], []
    checked = {snapshot}
    for key, parent in HOSTS.items():
        if host not in (key, "both"):
            continue
        directory = root / parent / "skills"
        if any(p.is_symlink() or (exists(p) and not p.is_dir())
               for p in (directory.parent, directory)):
            raise ValueError(f"Invalid host directory {directory}")
        current = store / key
        old = None
        if current.is_symlink():
            old = Path(os.readlink(current))
            if old.parent != store or not re.fullmatch("[0-9a-f]{40}|[0-9a-f]{64}", old.name):
                raise ValueError(f"Foreign pointer {current} -> {old}")
        elif exists(current):
            raise ValueError(f"Occupied pointer {current}")
        print(f"{key} managed revision {old.name if old else 'none'}")
        if old and old not in checked:
            if old.is_symlink() or not old.is_dir():
                raise ValueError(f"Invalid active snapshot {old}")
            _, active_files, _ = release(old.name)
            validate_tree(old, active_files)
            checked.add(old)
        if directory.is_dir():
            for link in directory.iterdir():
                if (link.name not in names and link.is_symlink()
                        and os.readlink(link) == str(current / "skills" / link.name)):
                    problems.append(f"Obsolete managed link {link}")
        if old != snapshot:
            if action == "doctor" or (old and action == "install"):
                problems.append(f"{key} requires install or update")
            switches.append(current)
        for name in names:
            link = directory / name
            target = current / "skills" / name
            if not exists(link):
                missing.append((link, target))
                if action == "doctor":
                    problems.append(f"Missing {link}")
            elif not link.is_symlink() or os.readlink(link) != str(target):
                actual = os.readlink(link) if link.is_symlink() else "local entry"
                problems.append(f"Unmanaged {link} -> {actual}")

    if problems:
        raise ValueError("\n".join(problems))
    if action == "doctor":
        if not snapshot.is_dir():
            raise ValueError(f"Missing {snapshot}")
        return

    store.mkdir(exist_ok=True)
    if not exists(snapshot):
        with tempfile.TemporaryDirectory(dir=store) as tmp:
            staged = Path(tmp) / "release"
            for path, data in files.items():
                dest = staged / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
            validate_tree(staged, files)
            staged.rename(snapshot)
    for link, target in missing:
        link.parent.mkdir(parents=True, exist_ok=True)
        link.symlink_to(target)
    for pointer in switches:
        with tempfile.TemporaryDirectory(dir=store) as tmp:
            staged = Path(tmp) / "current"
            staged.symlink_to(snapshot)
            staged.replace(pointer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("install", "update", "doctor"))
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--host", choices=(*HOSTS, "both"), required=True)
    parser.add_argument("--ref", default="HEAD")
    try:
        manage(**vars(parser.parse_args()))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
    print("OK")
