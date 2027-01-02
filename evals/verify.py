"""Run BeeStack's local regression suites and require the named checks to execute."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
REQUIRED = {
    "coordination": {
        "test_status.QueueTest.test_capacity_and_stale_base",
        "test_status.QueueTest.test_remote_is_opt_in",
        "test_status.QueueTest.test_checks_and_reviews",
        "test_status.QueueTest.test_retarget_at_same_commit",
        "test_status.QueueTest.test_invalid_pr",
        "test_status.QueueTest.test_unknown_parent_and_cycle",
    },
    "discovery": {
        "test_check.CheckerTests.test_supporting_file",
        "test_check.CheckerTests.test_distinct_fast_path_skips_limit",
        "test_check.CheckerTests.test_truncation_before_deduplication",
        "test_check.CheckerTests.test_new_file",
        "test_check.CheckerTests.test_modified_file",
    },
    "install": {
        "test_install.Installation.test_update_and_rollback",
        "test_install.Installation.test_preflight",
        "test_install.Installation.test_drift",
        "test_install.Installation.test_doctor_does_not_fetch_missing_objects",
        "test_install.Installation.test_local_replacement_cannot_redefine_pin",
        "test_install.Installation.test_changed_active_snapshot",
        "test_install.Installation.test_obsolete_managed_link",
        "test_install.Installation.test_incomplete_source",
    },
}


def main():
    failed = False
    for folder, required in REQUIRED.items():
        suite = unittest.TestLoader().discover(str(ROOT / folder))
        result = unittest.TextTestRunner(verbosity=2, resultclass=Results).run(suite)
        for missing in sorted(required - result.passed):
            print(f"Missing successful check in {folder}: {missing}")
            failed = True
        if not result.wasSuccessful():
            failed = True
    return int(failed)


class Results(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.passed = set()

    def addSuccess(self, test):
        super().addSuccess(test)
        self.passed.add(test.id())


if __name__ == "__main__":
    raise SystemExit(main())
