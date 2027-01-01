import importlib.util
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

source = Path(__file__).resolve().parents[2] / "skills/bee/scripts/status.py"
spec = importlib.util.spec_from_file_location("queue_status", source)
status = importlib.util.module_from_spec(spec)
spec.loader.exec_module(status)


class QueueTest(unittest.TestCase):
    def setUp(self):
        self.parent = dict(state="delivered", base="main", branch="api", checked=["a", "b"])
        self.work = dict(api=self.parent, form=dict(state="pending", needs=["api"]),
                         docs=dict(state="pending"), art=dict(state="pending", hold="style"))
        self.plan = dict(limit=3, active=2, work=self.work)

    def render(self, github=False):
        with patch.object(status, "revision", side_effect=["a", "b"]):
            return "\n".join(status.report(self.plan, github))

    def test_capacity_and_stale_base(self):
        good = self.render()
        self.assertIn("Free slots: 1", good)
        self.assertNotIn("check api", good)
        self.parent["checked"][0] = "old"
        result = self.render()
        for s in ("recheck base/head", "form - held | check api",
                  "docs - candidate | check gates", "art - held | style"):
            self.assertIn(s, result)

    def test_remote_is_opt_in(self):
        self.parent["pr"] = 1
        with patch.object(status, "pull") as query:
            self.assertIn("PR unchecked", self.render())
            query.assert_not_called()
            query.side_effect = subprocess.TimeoutExpired("gh", 20)
            self.assertIn("check api", self.render(True))

    def test_checks_and_reviews(self):
        self.parent["pr"] = 1
        pr = dict(state="OPEN", baseRefOid="a", headRefOid="b", reviewDecision="",
                  baseRefName="main", headRefName="api", latestReviews=[], isDraft=False,
                  statusCheckRollup=[dict(state="SUCCESS")])
        with patch.object(status, "pull", return_value=pr):
            self.assertNotIn("check api", self.render(True))
            pr.update(baseRefOid="z", reviewDecision="CHANGES_REQUESTED",
                      statusCheckRollup=[dict(name="test", conclusion="FAILURE"),
                                         dict(context="build", state="PENDING")])
            result = self.render(True)
            for s in ("PR drift", "CHANGES_REQUESTED", "test: FAILURE", "build: PENDING", "check api"):
                self.assertIn(s, result)
            pr.update(statusCheckRollup=[])
            self.assertIn("no checks reported", self.render(True))

    def test_retarget_at_same_commit(self):
        self.parent["pr"] = 1
        pr = dict(state="OPEN", baseRefOid="a", headRefOid="b", reviewDecision="",
                  baseRefName="staging", headRefName="api", latestReviews=[], isDraft=False,
                  statusCheckRollup=[dict(state="SUCCESS")])
        with patch.object(status, "pull", return_value=pr):
            self.assertIn("check api", self.render(True))
            self.parent["target"] = "staging"
            self.assertNotIn("check api", self.render(True))
            pr["headRefName"] = "fork"
            self.assertIn("PR drift", self.render(True))
            pr.update(headRefName="api", latestReviews=[dict(state="CHANGES_REQUESTED")])
            self.assertIn("review findings", self.render(True))

    def test_invalid_pr(self):
        self.parent["pr"] = 0
        self.assertIn("check api", self.render(True))

    def test_unknown_parent_and_cycle(self):
        for parent in ("missing", "form"):
            self.parent["needs"] = [parent]
            with self.assertRaises(ValueError):
                self.render()
