"""Profile art: well-formed and readable, in step with the data, and everything the README points at exists."""
import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import render_profile_art as art  # noqa: E402

PROFILE = json.loads((ROOT / "data" / "profile.json").read_text())
BOARD = json.loads((ROOT / "data" / "scoreboard.json").read_text())
SVG = "{http://www.w3.org/2000/svg}"


def row(repo, tests, conclusion="success", suites=0):
    return {
        "repo": repo,
        "tests": tests,
        "suites": suites,
        "conclusion": conclusion,
        "run_date": "2026-01-02",
        "run_url": "https://example.test/1",
    }


def luminance(colour):
    channels = [int(colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


class Rendering(unittest.TestCase):
    def test_every_piece_comes_in_two_sizes_and_two_themes_and_parses(self):
        files = art.render_all(PROFILE, BOARD)
        self.assertEqual(len(files), (2 + len(PROFILE["projects"])) * 4)
        for name, body in files.items():
            root = ET.fromstring(body)  # raises if not well-formed XML
            shown = [root.get("aria-label")] + ["".join(t.itertext()) for t in root.iter(f"{SVG}text")]
            self.assertTrue(shown[0], name)
            self.assertGreater(len(shown), 3, name)
            self.assertNotIn("{", "".join(shown), f"{name} has an unfilled placeholder")

    def test_text_colours_meet_wcag_aa_on_their_background(self):
        for theme, colours in art.THEMES.items():
            back = luminance(colours["bg"])
            for key in art.TEXT_COLOURS:
                fore = luminance(colours[key])
                ratio = (max(fore, back) + 0.05) / (min(fore, back) + 0.05)
                self.assertGreaterEqual(ratio, 4.5, f"{theme} {key} is {ratio:.2f}:1")

    def test_motion_never_hides_content_when_it_does_not_run(self):
        # Some renderers ignore CSS animation and some readers turn it off. Either way the resting state,
        # which is everything outside @keyframes, must be the finished picture.
        animated = 0
        for name, body in art.render_all(PROFILE, BOARD).items():
            resting = re.sub(r"@keyframes \w+\{(?:[^{}]*\{[^{}]*\})*\}", "", body)
            self.assertNotIn("@keyframes", resting, name)
            self.assertNotRegex(resting, r'opacity[:=]"?0(?![.\d])', f"{name} rests invisible")
            if "animation:" in body:
                animated += 1
                self.assertIn("prefers-reduced-motion:reduce", body, name)
        self.assertGreater(animated, 0)

    def test_an_award_is_shown_on_its_project_strip_only(self):
        for index, project in enumerate(PROFILE["projects"], 1):
            for narrow in (False, True):
                words = " ".join(ET.fromstring(art.strip(project, index, BOARD, "dark", narrow)).itertext())
                if "award" in project:
                    self.assertIn(project["award"].upper(), words)
                else:
                    self.assertNotIn("AWARD", words)
                    self.assertNotIn("FINALIST", words)

    def test_committed_art_matches_the_data(self):
        for name, body in art.render_all(PROFILE, BOARD).items():
            self.assertEqual((ROOT / "art" / name).read_text(), body, f"{name} is stale: run render_profile_art.py")
        self.assertEqual({p.name for p in (ROOT / "art").glob("*.svg")}, set(art.render_all(PROFILE, BOARD)))


class LiveNumbers(unittest.TestCase):
    def test_total_counts_only_repos_whose_ci_is_passing(self):
        board = {"repos": [row("o/a", 10), row("o/b", 5, "failure"), row("o/c", 0, suites=3)]}
        self.assertEqual(art.totals(board), (10, 1))
        self.assertEqual(art.fill_in("{tests_total} in {tests_repos}, {tests:o/b}", board), "10 in 1, 5")

    def test_unknown_placeholder_is_an_error_not_a_silent_blank(self):
        with self.assertRaises(KeyError):
            art.fill_in("{tests:o/missing}", {"repos": [row("o/a", 1)]})

    def test_failing_repo_is_shown_as_failing(self):
        board = {"repos": [row("o/a", 1234), row("o/b", 5, "failure")]}
        words = " ".join(ET.fromstring(art.scoreboard(board, "light", False)).itertext())
        self.assertIn("failing", words)
        self.assertIn("1,234", words)

    def test_emphasis_follows_the_phrase_across_line_breaks(self):
        lines = art.emphasised(["I build agents", "and measure whether", "they work."], "measure whether they work.")
        self.assertEqual(lines[0], "I build agents")
        self.assertEqual(lines[1], 'and <tspan font-style="italic">measure whether</tspan>')
        self.assertEqual(lines[2], '<tspan font-style="italic">they work.</tspan>')


class Readme(unittest.TestCase):
    def test_every_local_file_the_readme_points_at_exists(self):
        readme = (ROOT / "README.md").read_text()
        targets = re.findall(r'(?:src|srcset|href)="([^"]+)"', readme) + re.findall(r"\]\(([^)]+)\)", readme)
        local = [t for t in targets if not re.match(r"[a-z]+:", t)]
        self.assertTrue(local)
        for target in local:
            self.assertTrue((ROOT / target).is_file(), f"README points at missing file {target}")


class Workflow(unittest.TestCase):
    def test_scheduled_commits_are_never_attributed_to_a_person(self):
        # A bot commit carrying the owner's identity counts as their contribution and props up their streak.
        text = (ROOT / ".github" / "workflows" / "update-profile-art.yml").read_text()
        for key in ("commit_user_name", "commit_user_email", "commit_author"):
            values = re.findall(rf"^\s*{key}:\s*(.+)$", text, re.M)
            self.assertEqual(len(values), 1, key)
            self.assertIn("github-actions[bot]", values[0], key)


if __name__ == "__main__":
    unittest.main()
