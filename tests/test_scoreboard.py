"""Scoreboard fetcher: log parsing, matrix de-duplication and the keep-last-known rules. Stdlib only, no network."""
import json
import sys
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_scoreboard as fs  # noqa: E402

STAMP = "2026-11-29T11:50:04.1234567Z "


class CountLog(unittest.TestCase):
    def test_each_runner_summary_line_is_counted(self):
        cases = {
            "279 passed in 84.09s (0:01:24)": {"tests": 279, "suites": 0},
            "======== 12 passed, 2 warnings in 3.10s ========": {"tests": 12, "suites": 0},
            "# pass 195": {"tests": 195, "suites": 0},
            "ℹ pass 7": {"tests": 7, "suites": 0},
            "Ran 197 tests in 48.084s": {"tests": 197, "suites": 0},
            "      Tests  117 passed (117)": {"tests": 117, "suites": 0},
            "🎉 All 10 test suites passed.": {"tests": 0, "suites": 10},
        }
        for line, expected in cases.items():
            self.assertEqual(fs.count_log(STAMP + line), expected, line)

    def test_timestamps_colour_codes_and_byte_order_mark_are_ignored(self):
        log = chr(0xFEFF) + STAMP + "\x1b[32m# pass 195\x1b[0m\n" + STAMP + "\x1b[1m279 passed\x1b[0m in 84.09s"
        self.assertEqual(fs.count_log(log), {"tests": 474, "suites": 0})

    def test_lookalike_lines_are_not_counted(self):
        log = "\n".join(
            [
                " Test Files  5 passed (5)",  # vitest counts files here, not tests
                "# tests 195",
                "# fail 0",
                "✅ PASS | Bill Splitting & IOU Ledger | 1049ms",
                "TOTAL: 30/30  (100.0%)",
            ]
        )
        self.assertEqual(fs.count_log(log), {"tests": 0, "suites": 0})


class CombineJobs(unittest.TestCase):
    def test_matrix_legs_count_once_and_distinct_jobs_add_up(self):
        jobs = {
            "test (18)": {"tests": 195, "suites": 0},
            "test (20)": {"tests": 195, "suites": 0},
            "test (22)": {"tests": 195, "suites": 0},
            "Front end tests and build": {"tests": 117, "suites": 0},
            "secrets": {"tests": 0, "suites": 0},
        }
        self.assertEqual(fs.combine_jobs(jobs), {"tests": 312, "suites": 0})


def fake_api(conclusion, logs):
    def get(path, token):
        if path == "/repos/o/r":
            return json.dumps({"default_branch": "trunk"})
        if path.startswith("/repos/o/r/actions/workflows/ci.yml/runs?branch=trunk"):
            run = {"id": 9, "conclusion": conclusion, "created_at": "2026-01-02T03:04:05Z", "html_url": "https://x/9"}
            return json.dumps({"workflow_runs": [run]})
        if path.startswith("/repos/o/r/actions/runs/9/jobs"):
            return json.dumps({"jobs": [{"id": i, "name": name} for i, name in enumerate(logs)]})
        if path.startswith("/repos/o/r/actions/jobs/"):
            return list(logs.values())[int(path.split("/")[-2])]
        raise AssertionError(path)

    return get


class FetchRepo(unittest.TestCase):
    def test_passing_run_reports_its_counts_and_date(self):
        get = fake_api("success", {"test (20)": "# pass 5", "test (22)": "# pass 5", "lint": "ok"})
        row = fs.fetch_repo("o/r", "ci.yml", "t", get=get)
        self.assertEqual(
            row,
            {
                "repo": "o/r",
                "tests": 5,
                "suites": 0,
                "conclusion": "success",
                "run_date": "2026-01-02",
                "run_url": "https://x/9",
            },
        )

    def test_failing_run_keeps_the_last_known_count_but_shows_as_failing(self):
        row = fs.fetch_repo("o/r", "ci.yml", "t", get=fake_api("failure", {"test": "# pass 3"}))
        self.assertEqual((row["tests"], row["conclusion"]), (0, "failure"))
        merged = fs.merge(row, {"repo": "o/r", "tests": 5, "suites": 0})
        self.assertEqual((merged["tests"], merged["conclusion"]), (5, "failure"))

    def test_a_fresh_count_replaces_the_previous_one(self):
        row = fs.fetch_repo("o/r", "ci.yml", "t", get=fake_api("success", {"test": "# pass 8"}))
        self.assertEqual(fs.merge(row, {"repo": "o/r", "tests": 5, "suites": 0})["tests"], 8)


class Redirects(unittest.TestCase):
    def follow(self, target):
        req = urllib.request.Request("https://api.github.com/x", headers={"Authorization": "Bearer t"})
        return fs._DropAuthOnRedirect().redirect_request(req, None, 302, "Found", {}, target)

    def test_token_is_not_forwarded_to_another_host(self):
        self.assertNotIn("Authorization", self.follow("https://blob.example.test/log").headers)

    def test_token_is_kept_on_the_same_host(self):
        self.assertIn("Authorization", self.follow("https://api.github.com/y").headers)


if __name__ == "__main__":
    unittest.main()
