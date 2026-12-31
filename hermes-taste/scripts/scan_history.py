#!/usr/bin/env python3
"""Scan a Hermes profile's state.db session tree for user correction candidates."""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
import sys
from pathlib import Path

DEFAULT_HOME = Path(os.environ.get("HERMES_HOME", str(Path.home() / ".hermes")))
SNIPPET_CHARS = 240
SIGNALS = re.compile(
    r"(?:"
    r"\bno,?\s+(?:I|that|not|you)\b|"
    r"\bnot that\b|\bdon'?t\b|\bdo not\b|\bnever\b|\balways\b|"
    r"\bI (?:prefer|would prefer|'d prefer|meant|mean|said)\b|"
    r"\binstead of\b|\btoo (?:long|short|formal|verbose|much)\b|"
    r"\bactually\b|\bstop\b|\bfrom now on\b|\bnext time\b|"
    r"\bplease (?:just|don'?t)\b|\bthat'?s not\b|\bthat'?s right\b|"
    r"\byes,?\s+like that\b|\bperfect\b|\bexactly\b"
    r")",
    re.I,
)


def load_sessions(conn: sqlite3.Connection) -> list[dict]:
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.execute(
            "SELECT id, parent_session_id, title, started_at, archived, hidden, "
            "message_count FROM sessions"
        )
    except sqlite3.OperationalError:
        cur = conn.execute(
            "SELECT id, parent_session_id, title, started_at FROM sessions"
        )
    return [dict(r) for r in cur.fetchall()]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db", default=str(DEFAULT_HOME / "state.db"))
    ap.add_argument("--out", help="write the markdown here instead of stdout")
    ap.add_argument("--limit", type=int, default=200)
    args = ap.parse_args()

    db = Path(args.db)
    if not db.is_file():
        print(f"state.db not found: {db}", file=sys.stderr)
        return 2

    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    sessions = load_sessions(conn)
    by_id = {s["id"]: s for s in sessions}
    children: dict[str, list[str]] = {}
    roots: list[str] = []
    for s in sessions:
        parent = s.get("parent_session_id")
        if parent and parent in by_id:
            children.setdefault(parent, []).append(s["id"])
        else:
            roots.append(s["id"])

    user_rows = conn.execute(
        "SELECT id, session_id, content FROM messages "
        "WHERE role = 'user' AND content IS NOT NULL ORDER BY id"
    ).fetchall()
    scanned = 0
    candidates: list[tuple[str, int, str]] = []
    for row in user_rows:
        content = row[2]
        if not isinstance(content, str):
            continue
        scanned += 1
        text = " ".join(content.split())
        if text and SIGNALS.search(text):
            candidates.append((row[1], row[0], text[:SNIPPET_CHARS]))
    candidates = candidates[: args.limit]

    lines = [
        "# Hermes taste candidates",
        "",
        f"- DB: `{db}`",
        f"- Sessions: **{len(sessions)}** threads ({len(roots)} roots, "
        f"{len(sessions) - len(roots)} branch/sub-thread)",
        f"- User messages scanned: **{scanned}**; candidates: **{len(candidates)}**",
        "",
        "## Session tree",
        "",
    ]

    def walk(sid: str, depth: int, seen: set[str]) -> list[str]:
        if sid in seen:
            return []
        seen.add(sid)
        s = by_id[sid]
        title = " ".join(str(s.get("title") or "untitled").split())
        msgs = s.get("message_count")
        extra = f" ({msgs} msgs)" if msgs is not None else ""
        if depth == 0:
            out = [f"- `{sid}` — {title}{extra}"]
        else:
            parent = s.get("parent_session_id") or "?"
            out = [f"{'  ' * depth}- `{sid}` — {title} (branch of `{parent}`){extra}"]
        for child in sorted(children.get(sid, [])):
            out.extend(walk(child, depth + 1, seen))
        return out

    seen: set[str] = set()
    for root in sorted(roots):
        lines.extend(walk(root, 0, seen))
    lines.extend(["", "## Candidates", ""])
    for sid, mid, text in candidates:
        lines.extend([f"### session `{sid}` · msg `{mid}`", "", f"> {text}", ""])
    md = "\n".join(lines).rstrip() + "\n"

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"wrote {out} ({len(candidates)} candidates, {len(sessions)} threads)")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
