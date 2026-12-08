"""-> art/*.svg: the profile header, one strip per project and the test scoreboard.

Each piece is written four times: wide and narrow (phones), light and dark. The README picks one with <picture>.
GitHub embeds SVGs as <img>, so there are no web fonts and no JS: text is set in system font stacks, and every
right-hand column is anchored at its right edge so the layout holds whatever fonts the reader has.
"""
import json
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / "art"

SERIF = "ui-serif,'New York','Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"

# Every text colour clears 4.5:1 on its background (tests/test_art.py checks this).
THEMES = {
    "light": {
        "bg": "#FBF7EE", "ink": "#15130F", "mute": "#6B655A", "rule": "#D9D2C3", "accent": "#C8371F", "ok": "#1C6B36",
    },
    "dark": {
        "bg": "#14161B", "ink": "#F2EEE4", "mute": "#9A968C", "rule": "#2C3038", "accent": "#FF6A4D", "ok": "#4CC774",
    },
}
TEXT_COLOURS = ("ink", "mute", "accent", "ok")


def text(x, y, body, font, size, fill, anchor=None, spacing=None, weight=None, raw=False):
    """One <text>. `body` is escaped unless raw=True (used when it already holds <tspan>s)."""
    attrs = [f'class="{font}"', f'x="{x}"', f'y="{y}"', f'font-size="{size}"', f'fill="{fill}"']
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    if spacing:
        attrs.append(f'letter-spacing="{spacing}"')
    if weight:
        attrs.append(f'font-weight="{weight}"')
    return f"<text {' '.join(attrs)}>{body if raw else escape(body)}</text>"


def span(body, **attrs):
    return "<tspan " + " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in attrs.items()) + f">{escape(body)}</tspan>"


def hline(x1, x2, y, colour):
    return f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{colour}"/>'


def svg(width, height, label, c, parts):
    style = f".s{{font-family:{SERIF}}}.m{{font-family:{MONO}}}.n{{font-family:{SANS}}}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-label={quoteattr(label)}>'
        f"<title>{escape(label)}</title><style>{style}</style>"
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="14" fill="{c["bg"]}" '
        f'stroke="{c["rule"]}"/>' + "".join(parts) + "</svg>\n"
    )


def totals(board):
    """Tests that passed in CI, and how many repos they come from. A failing repo does not count."""
    counted = [r for r in board["repos"] if r["conclusion"] == "success" and r["tests"]]
    return sum(r["tests"] for r in counted), len(counted)


def fill_in(value, board):
    """Replace {tests_total}, {tests_repos} and {tests:owner/repo} with live numbers from the scoreboard."""
    total, repos = totals(board)
    value = value.replace("{tests_total}", f"{total:,}").replace("{tests_repos}", str(repos))
    for row in board["repos"]:
        value = value.replace("{tests:" + row["repo"] + "}", f"{row['tests']:,}")
    if "{" in value:
        raise KeyError(f"unknown placeholder in {value!r}")
    return value


def emphasised(lines, phrase):
    """Per line, the markup that sets `phrase` (which may run across line breaks) in italics."""
    start = " ".join(lines).find(phrase)
    end = start + len(phrase) if start >= 0 else -1
    out, offset = [], 0
    for line in lines:
        lo, hi = max(start, offset) - offset, min(end, offset + len(line)) - offset
        if start < 0 or lo >= hi:
            out.append(escape(line))
        else:
            out.append(escape(line[:lo]) + span(line[lo:hi], font_style="italic") + escape(line[hi:]))
        offset += len(line) + 1
    return out


def masthead(p, c, x, y, size):
    place = "".join(f"  /  {part.upper()}" for part in p["place"])
    body = span(p["name"].upper(), fill=c["ink"], font_weight="700") + span(place, fill=c["mute"])
    return [
        f'<rect x="{x}" y="{y - size + 2}" width="{size - 3}" height="{size - 3}" fill="{c["accent"]}"/>',
        text(x + size + 4, y, body, "m", size, c["mute"], spacing="1.2", raw=True),
    ]


def header(p, board, theme, narrow):
    c = THEMES[theme]
    stats = [{k: fill_in(v, board) for k, v in s.items()} for s in p["stats"]]
    label = f"{p['name']}. {' '.join(p['tagline'])} " + " ".join(
        f"{s['value']} {s['label']} ({s['sub']})." for s in stats
    )
    if narrow:
        width, pad, lines, size, top, lead = 360, 24, p["tagline_narrow"], 29, 86, 36
    else:
        width, pad, lines, size, top, lead = 860, 44, p["tagline"], 42, 114, 50
    parts = masthead(p, c, pad, 42 if narrow else 50, 11 if narrow else 12)
    for i, line in enumerate(emphasised(lines, p["tagline_emphasis"])):
        parts.append(text(pad, top + i * lead, line, "s", size, c["ink"], raw=True))
    rule = top + (len(lines) - 1) * lead + (26 if narrow else 36)
    parts.append(hline(pad, width - pad, rule, c["rule"]))
    if narrow:
        for i, s in enumerate(stats):
            base = rule + i * 84
            if i:
                parts.append(hline(pad, width - pad, base, c["rule"]))
            parts.append(text(pad, base + 40, s["value"], "s", 32, c["accent"]))
            parts.append(text(pad, base + 58, s["label"].upper(), "m", 11, c["ink"], spacing="0.9"))
            parts.append(text(pad, base + 74, s["sub"], "n", 12, c["mute"]))
        height = rule + len(stats) * 84 + 6
    else:
        column = (width - 2 * pad) / len(stats)
        for i, s in enumerate(stats):
            x = round(pad + i * column + (20 if i else 0))
            if i:
                parts.append(
                    f'<line x1="{x - 20}" x2="{x - 20}" y1="{rule + 20}" y2="{rule + 102}" stroke="{c["rule"]}"/>'
                )
            parts.append(text(x, rule + 58, s["value"], "s", 44, c["accent"]))
            parts.append(text(x, rule + 82, s["label"].upper(), "m", 11, c["ink"], spacing="0.9"))
            parts.append(text(x, rule + 100, s["sub"], "n", 12.5, c["mute"]))
        height = rule + 124
    return svg(width, height, label, c, parts)


def strip(project, index, board, theme, narrow):
    c = THEMES[theme]
    value, sub = fill_in(project["value"], board), fill_in(project["sub"], board)
    label = f"{project['name']}: {project['kind']}. {value} {project['label']}, {sub}."
    kind = span(f"{index:02d}", fill=c["accent"], font_weight="700") + span("  " + project["kind"].upper())
    if narrow:
        width, height, pad = 360, 158, 22
        right = width - pad
        parts = [
            text(pad, 34, kind, "m", 10.5, c["mute"], spacing="0.9", raw=True),
            text(pad, 68, project.get("name_narrow", project["name"]), "s", 26, c["ink"]),
            text(pad, 90, project["stack"], "n", 11.5, c["mute"]),
            hline(pad, right, 104, c["rule"]),
            text(pad, 141, value, "s", 32, c["accent"]),
            text(right, 127, project["label"].upper(), "m", 10.5, c["ink"], anchor="end", spacing="0.9"),
            text(right, 143, sub, "n", 11.5, c["mute"], anchor="end"),
        ]
    else:
        width, height, pad = 860, 128, 36
        right = width - pad
        parts = [
            text(pad, 40, kind, "m", 11, c["mute"], spacing="1.1", raw=True),
            text(pad, 82, project["name"], "s", 34, c["ink"]),
            text(pad, 107, project["stack"], "n", 13, c["mute"]),
            text(right, 74, value, "s", 46, c["accent"], anchor="end"),
            text(right, 97, project["label"].upper(), "m", 11, c["ink"], anchor="end", spacing="1.1"),
            text(right, 114, sub, "n", 12.5, c["mute"], anchor="end"),
        ]
    return svg(width, height, label, c, parts)


def _when(iso):
    day = date.fromisoformat(iso)
    return f"{day.day} {day:%b %Y}"


def scoreboard(board, theme, narrow):
    c = THEMES[theme]
    rows = board["repos"]
    total, repos = totals(board)
    label = "Test scoreboard, read from each repo's latest CI run. " + " ".join(
        f"{r['repo'].split('/')[1]}: {r['tests'] or r['suites']} {'tests' if r['tests'] else 'suites'}, "
        f"{'passing' if r['conclusion'] == 'success' else 'failing'}, {_when(r['run_date'])}."
        for r in rows
    )
    width, pad, pitch = (360, 22, 52) if narrow else (860, 44, 38)
    right = width - pad
    top = 58
    parts = [
        f'<rect x="{pad}" y="29" width="9" height="9" fill="{c["accent"]}"/>',
        text(pad + 16, 38, "TEST SCOREBOARD", "m", 12, c["ink"], spacing="1.2", weight="700"),
        hline(pad, right, top, c["rule"]),
    ]
    if not narrow:
        parts.append(
            text(right, 38, "READ FROM EACH REPO'S LATEST CI RUN", "m", 11, c["mute"], anchor="end", spacing="1.1")
        )
    for i, r in enumerate(rows):
        name = r["repo"].split("/")[1]
        count, unit = (r["tests"], "tests") if r["tests"] else (r["suites"], "suites")
        passing = r["conclusion"] == "success"
        state, colour = ("passing", c["ok"]) if passing else ("failing", c["accent"])
        y = top + i * pitch
        if narrow:
            parts += [
                text(pad, y + 22, name, "m", 12.5, c["ink"]),
                text(right, y + 22, f"{count:,} {unit}", "m", 12.5, c["ink"], anchor="end", weight="700"),
                f'<circle cx="{pad + 4}" cy="{y + 36}" r="3.5" fill="{colour}"/>',
                text(pad + 14, y + 40, state, "m", 11, c["mute"]),
                text(right, y + 40, _when(r["run_date"]), "m", 11, c["mute"], anchor="end"),
            ]
        else:
            parts += [
                text(pad, y + 25, name, "m", 14, c["ink"]),
                text(540, y + 26, f"{count:,}", "s", 21, c["ink"], anchor="end"),
                text(549, y + 25, unit, "m", 12, c["mute"]),
                f'<circle cx="646" cy="{y + 20}" r="4" fill="{colour}"/>',
                text(658, y + 25, state, "m", 12, c["ink"]),
                text(right, y + 25, _when(r["run_date"]), "m", 12, c["mute"], anchor="end"),
            ]
        parts.append(hline(pad, right, y + pitch, c["rule"]))
    foot = top + len(rows) * pitch
    summary = f"tests passing in CI across {repos} repos"
    if narrow:
        parts += [
            text(pad, foot + 36, f"{total:,}", "s", 28, c["accent"]),
            text(right, foot + 34, summary, "n", 11.5, c["mute"], anchor="end"),
        ]
        height = foot + 56
    else:
        parts += [
            text(540, foot + 36, f"{total:,}", "s", 28, c["accent"], anchor="end"),
            text(549, foot + 34, summary, "m", 12, c["ink"]),
        ]
        height = foot + 58
    return svg(width, height, label, c, parts)


def render_all(profile, board):
    """-> {file name: svg text} for every piece, size and theme."""
    out = {}
    for narrow in (False, True):
        for theme in THEMES:
            suffix = f"{'narrow' if narrow else 'wide'}-{theme}.svg"
            out[f"header-{suffix}"] = header(profile, board, theme, narrow)
            out[f"scoreboard-{suffix}"] = scoreboard(board, theme, narrow)
            for index, project in enumerate(profile["projects"], 1):
                out[f"project-{project['slug']}-{suffix}"] = strip(project, index, board, theme, narrow)
    return out


def main():
    profile = json.loads((ROOT / "data" / "profile.json").read_text())
    board = json.loads((ROOT / "data" / "scoreboard.json").read_text())
    ART.mkdir(exist_ok=True)
    files = render_all(profile, board)
    for stale in set(p.name for p in ART.glob("*.svg")) - set(files):
        (ART / stale).unlink()
    for name, body in files.items():
        (ART / name).write_text(body)
    print(f"wrote {len(files)} files to {ART.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
