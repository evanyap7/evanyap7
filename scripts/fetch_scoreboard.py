"""-> data/scoreboard.json: test counts read from the log of each repo's latest CI run on its default branch.

Stdlib only. Needs GITHUB_TOKEN (or GH_TOKEN) because GitHub serves job logs to signed-in callers only.
A repo that cannot be read, or whose latest run failed, keeps its last known count, so a bad day never
blanks the scoreboard. Nothing time-of-check is written, so the file only changes when CI results do.
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "data" / "profile.json"
OUT = ROOT / "data" / "scoreboard.json"
API = "https://api.github.com"

# One summary line per test runner. Counts are only trusted from a run that concluded "success".
COUNTERS = [
    (re.compile(r"^(?:=+ )?(\d+) passed(?:, [^=]*)? in [\d.]+s"), "tests"),  # pytest
    (re.compile(r"^(?:#|ℹ) pass (\d+)\s*$"), "tests"),  # node --test (TAP and spec reporters)
    (re.compile(r"^Ran (\d+) tests? in "), "tests"),  # unittest
    (re.compile(r"^\s*Tests\s+(\d+) passed"), "tests"),  # vitest
    (re.compile(r"All (\d+) test suites passed"), "suites"),  # EGO's suite runner
]
_NOISE = re.compile(r"^\d{4}-\d\d-\d\dT[\d:.]+Z ?|\x1b\[[0-9;]*[A-Za-z]")
_MATRIX = re.compile(r"\s*\([^)]*\)$")


def count_log(text):
    """Sum the runner summary lines in one job's log -> {"tests": n, "suites": m}."""
    counts = {"tests": 0, "suites": 0}
    for raw in text.splitlines():
        line = _NOISE.sub("", raw.lstrip(chr(0xFEFF)))  # logs start with a byte-order mark
        for pattern, unit in COUNTERS:
            match = pattern.search(line)
            if match:
                counts[unit] += int(match.group(1))
                break
    return counts


def combine_jobs(job_counts):
    """{job name: counts} -> totals. Matrix legs ("test (18)", "test (20)") run the same tests, so take the max."""
    groups = {}
    for name, counts in job_counts.items():
        best = groups.setdefault(_MATRIX.sub("", name), {"tests": 0, "suites": 0})
        for unit in best:
            best[unit] = max(best[unit], counts[unit])
    return {unit: sum(g[unit] for g in groups.values()) for unit in ("tests", "suites")}


class _DropAuthOnRedirect(urllib.request.HTTPRedirectHandler):
    """Log downloads redirect to blob storage, which rejects a request that still carries the GitHub token."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None and urlsplit(newurl).netloc != urlsplit(req.full_url).netloc:
            new.headers.pop("Authorization", None)
            new.unredirected_hdrs.pop("Authorization", None)
        return new


def _get(path, token):
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.build_opener(_DropAuthOnRedirect).open(req, timeout=60) as resp:
        return resp.read().decode("utf-8", "replace")


def fetch_repo(repo, workflow, token, get=_get):
    """Latest completed run of `workflow` on the default branch -> a scoreboard row (counts 0 unless it passed)."""
    branch = json.loads(get(f"/repos/{repo}", token))["default_branch"]
    runs = json.loads(
        get(f"/repos/{repo}/actions/workflows/{workflow}/runs?branch={branch}&status=completed&per_page=1", token)
    )["workflow_runs"]
    if not runs:
        raise LookupError(f"{repo}: no completed {workflow} run on {branch}")
    run = runs[0]
    row = {
        "repo": repo,
        "tests": 0,
        "suites": 0,
        "conclusion": run["conclusion"],
        "run_date": run["created_at"][:10],
        "run_url": run["html_url"],
    }
    if run["conclusion"] == "success":
        jobs = json.loads(get(f"/repos/{repo}/actions/runs/{run['id']}/jobs?per_page=100", token))["jobs"]
        logs = {job["name"]: count_log(get(f"/repos/{repo}/actions/jobs/{job['id']}/logs", token)) for job in jobs}
        row.update(combine_jobs(logs))
    return row


def merge(row, previous):
    """Keep the last known counts when this run gave none (it failed, or its log had no summary line)."""
    if previous and not (row["tests"] or row["suites"]):
        row = {**row, "tests": previous["tests"], "suites": previous["suites"]}
    return row


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    wanted = json.loads(PROFILE.read_text())["scoreboard"]
    previous = {r["repo"]: r for r in json.loads(OUT.read_text())["repos"]} if OUT.exists() else {}
    rows, failed = [], 0
    for item in wanted:
        repo = item["repo"]
        try:
            rows.append(merge(fetch_repo(repo, item["workflow"], token), previous.get(repo)))
        except Exception as err:  # noqa: BLE001 - one unreadable repo must not blank the others
            failed += 1
            print(f"warning: {repo}: {err}; keeping the last known row", file=sys.stderr)
            if repo in previous:
                rows.append(previous[repo])
    OUT.write_text(json.dumps({"repos": rows}, indent=2) + "\n")
    for row in rows:
        print(f"{row['repo']}: {row['tests']} tests, {row['suites']} suites, {row['conclusion']}, {row['run_date']}")
    if failed == len(wanted):
        sys.exit("error: no repo could be read; check the token")


if __name__ == "__main__":
    main()
