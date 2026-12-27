import os
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import field


class FieldTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "private" / "results.jsonl"

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, **changes):
        row = dict(condition="plugin", acceptance="unchanged", correctness="correct",
                   elapsed=120, edit=0, interruptions=1)
        row.update(changes)
        field.record(self.path, **row)

    def test_counts_distinct_outcomes_and_metrics(self):
        self.add()
        self.add(acceptance="revised", correctness="incorrect", elapsed=30,
                 edit=20, interruptions=2)
        group = field.summarize(self.path)["plugin"]
        self.assertEqual(group["n"], 2)
        self.assertEqual(group["acceptance"]["unchanged"], 1)
        self.assertEqual(group["acceptance"]["revised"], 1)
        self.assertEqual(group["correctness"]["incorrect"], 1)
        self.assertEqual((group["elapsed_seconds"], group["edit_seconds"],
                          group["interruptions"]), (150, 20, 3))
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o600)

    def test_empty_report_and_input_validation(self):
        self.assertEqual(field.summarize(self.path)["off"]["n"], 0)
        with self.assertRaises(ValueError):
            self.add(elapsed=-1)
        with self.assertRaises(ValueError):
            self.add(acceptance="maybe")

    def test_symlink_rejected(self):
        target = Path(self.tmp.name) / "target"
        target.write_text("private\n")
        self.path.parent.mkdir(mode=0o700)
        self.path.symlink_to(target)
        with self.assertRaises(ValueError):
            self.add()

    def test_sensitive_existing_file_rejected(self):
        self.path.parent.mkdir(mode=0o700)
        self.path.write_text("{}\n")
        os.chmod(self.path, 0o644)
        with self.assertRaises(ValueError):
            field.summarize(self.path)

    def test_symlinked_ancestor_rejected_without_touching_target(self):
        real = Path(self.tmp.name) / "real"
        real.mkdir(mode=0o700)
        alias = Path(self.tmp.name) / "alias"
        alias.symlink_to(real, target_is_directory=True)
        with self.assertRaises(OSError):
            field.record(alias / "results.jsonl", "off", "unchanged", "correct", 1, 0, 0)
        self.assertFalse((real / "results.jsonl").exists())

    def test_shared_parent_is_left_unchanged_and_rejected(self):
        shared = Path(self.tmp.name) / "shared"
        shared.mkdir(mode=0o700)
        os.chmod(shared, 0o755)
        with self.assertRaises(ValueError):
            field.record(shared / "results.jsonl", "off", "unchanged", "correct", 1, 0, 0)
        self.assertEqual(shared.stat().st_mode & 0o777, 0o755)
        self.assertFalse((shared / "results.jsonl").exists())


if __name__ == "__main__":
    unittest.main()
