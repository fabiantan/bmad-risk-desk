# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "flask>=3.0",
#     "markdown>=3.5",
# ]
# ///
"""Vega — Risk Desk dashboard. Read-only on the sanctum."""

import json
import re
from datetime import date, timedelta
from pathlib import Path

import markdown
from flask import Flask, render_template

ROOT = Path(__file__).resolve().parent.parent
SANCTUM = ROOT / "_bmad" / "memory" / "bmad-risk-desk"
MEMORY = SANCTUM / "MEMORY.md"
BOND = SANCTUM / "BOND.md"
SESSIONS = SANCTUM / "sessions"
CALENDAR = SANCTUM / "calendar.json"

app = Flask(__name__)


def md_to_html(text: str) -> str:
    return markdown.markdown(text or "", extensions=["tables", "fenced_code"])


def extract_section(content: str, heading: str) -> str:
    """Return the body between a markdown heading and the next heading of equal/higher level."""
    pattern = re.compile(rf"^(#+)\s+{re.escape(heading)}\s*$")
    lines = content.splitlines()
    start = None
    level = None
    for i, line in enumerate(lines):
        m = pattern.match(line)
        if m:
            start = i + 1
            level = len(m.group(1))
            break
    if start is None:
        return ""
    end = len(lines)
    for i in range(start, len(lines)):
        m = re.match(r"^(#+)\s+", lines[i])
        if m and len(m.group(1)) <= level:
            end = i
            break
    return "\n".join(lines[start:end]).strip()


def parse_markdown_table(md: str) -> tuple[list[str], list[list[str]]]:
    """Parse the first markdown table found in md, returning (headers, rows)."""
    headers: list[str] = []
    rows: list[list[str]] = []
    for line in md.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if not cells:
            continue
        if all(re.match(r"^:?-+:?$", c) for c in cells):
            continue
        if not headers:
            headers = cells
            continue
        rows.append(cells)
    return headers, rows


def load_watchlist() -> list[dict]:
    if not BOND.exists():
        return []
    section = extract_section(BOND.read_text(), "Watchlist")
    headers, rows = parse_markdown_table(section)
    return [dict(zip(headers, r)) for r in rows]


def load_session_briefs(session_file: Path) -> list[dict]:
    text = session_file.read_text()
    section = extract_section(text, "Briefs")
    headers, rows = parse_markdown_table(section)
    records = []
    for r in rows:
        if len(r) != len(headers):
            continue
        record = dict(zip(headers, r))
        record["_date"] = session_file.stem
        records.append(record)
    return records


def load_verdict_history() -> list[dict]:
    if not SESSIONS.exists():
        return []
    records = []
    for f in sorted(SESSIONS.glob("*.md")):
        records.extend(load_session_briefs(f))
    records.sort(key=lambda r: (r.get("_date", ""), r.get("Time (MYT)", "")), reverse=True)
    return records


def latest_verdicts(history: list[dict], tickers: list[str]) -> dict:
    latest = {}
    for r in history:
        for t in tickers:
            if t in latest:
                continue
            if t in r and r[t]:
                latest[t] = {
                    "verdict": r[t],
                    "reason": r.get("One reason", ""),
                    "date": r.get("_date", ""),
                    "time": r.get("Time (MYT)", ""),
                    "mode": r.get("Mode", ""),
                }
    return latest


def load_calendar() -> list[dict]:
    if not CALENDAR.exists():
        return []
    events = json.loads(CALENDAR.read_text())
    today = date.today()
    window_end = today + timedelta(days=35)
    horizon_end = today + timedelta(days=75)
    out = []
    for e in events:
        d = date.fromisoformat(e["date"])
        if today <= d <= horizon_end:
            e["days_out"] = (d - today).days
            e["inside_window"] = d <= window_end
            out.append(e)
    return sorted(out, key=lambda x: x["date"])


@app.template_filter("verdict_class")
def verdict_class(v):
    if not v:
        return "unknown"
    s = str(v).lower().strip()
    if s.startswith("open"):
        return "open"
    if s.startswith("defer"):
        return "defer"
    if "hold" in s:
        return "hold"
    return "unknown"


@app.route("/")
def index():
    pending = extract_section(MEMORY.read_text() if MEMORY.exists() else "", "Pending Sparks")
    watchlist = load_watchlist()
    history = load_verdict_history()
    tickers = [w.get("Ticker / Sector", "") for w in watchlist]
    latest = latest_verdicts(history, tickers)
    return render_template(
        "index.html",
        pending_html=md_to_html(pending) if pending else None,
        watchlist=watchlist,
        latest=latest,
        calendar=load_calendar(),
        history=history,
        tickers=tickers,
        bond_html=md_to_html(BOND.read_text()) if BOND.exists() else "",
        today=date.today().isoformat(),
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
