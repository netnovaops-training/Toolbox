"""Tests for code/local/build_open.py. Run from the repo root: python -I -m unittest discover tests"""
import importlib.util
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True  # keep __pycache__ out of the repo
spec = importlib.util.spec_from_file_location("build_open", ROOT / "code/local/build_open.py")
bo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bo)

NO_TITLE = "---\ntype: project\nstatus: open\n---\nbody\n"
GOOD = "---\ntype: project\ntitle: ok\nstatus: open\ndate: 2026-01-01\n---\nbody\n"


def fake_git(*args):
    if args[0] == "diff":
        return "knowledge/projects/a.md knowledge/projects/b.md"
    if args[0] == "show":
        return NO_TITLE if args[1].endswith("a.md") else GOOD
    return "2026-01-01"


class EntriesOnBranch(unittest.TestCase):
    def test_entry_without_title_is_skipped(self):
        with mock.patch.object(bo, "git", fake_git):
            found = bo.entries_on_branch("tickets")
        self.assertEqual([e["title"] for e in found], ["ok"])

class LoadPrs(unittest.TestCase):
    def test_prs_flag_without_file_is_ignored(self):
        self.assertIsNone(bo.load_prs(["--prs"]))


if __name__ == "__main__":
    unittest.main()
