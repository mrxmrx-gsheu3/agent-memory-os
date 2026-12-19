#!/usr/bin/env python3
"""
memory_os.py — Shared Persistent Local Memory OS for All AI Agents.
Store, search, filter, delete & export compact AGENT_MEMORY.md for
Claude Code, Gemini CLI, Cursor, Windsurf, Codex & Ollama.
Copyright (c) 2026 Starlake (mrxmrx-gsheu3) — MIT License.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import uuid
from pathlib import Path
from typing import Any

HOME_DIR = Path.home() / ".agent-memory-os"
DB_FILE = HOME_DIR / "memories.json"
EXPORT_FILE = HOME_DIR / "AGENT_MEMORY.md"
CATEGORIES = ("profile", "projects", "rules", "workflows", "notes")


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def ensure_db() -> None:
    HOME_DIR.mkdir(parents=True, exist_ok=True)
    if not DB_FILE.exists():
        DB_FILE.write_text("[]\n", encoding="utf-8")


def load_all() -> list[dict[str, Any]]:
    ensure_db()
    try:
        return json.loads(DB_FILE.read_text(encoding="utf-8"))
    except Exception:
        return []


def save_all(items: list[dict[str, Any]]) -> None:
    ensure_db()
    DB_FILE.write_text(json.dumps(items, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def add_memory(title: str, content: str, category: str = "notes", tags: list[str] | None = None) -> dict[str, Any]:
    cat = category.strip().lower() if category else "notes"
    if cat not in CATEGORIES:
        cat = "notes"
    items = load_all()
    rec = {
        "id": uuid.uuid4().hex[:8],
        "title": title.strip(),
        "content": content.strip(),
        "category": cat,
        "tags": [t.strip().lower() for t in (tags or []) if t.strip()],
        "updated_at": now_iso(),
    }
    items.append(rec)
    save_all(items)
    return rec


def list_memories(category: str | None = None) -> list[dict[str, Any]]:
    items = load_all()
    if category and category != "all":
        c = category.strip().lower()
        items = [m for m in items if m.get("category") == c]
    return list(reversed(items))


def search_memories(query: str) -> list[dict[str, Any]]:
    q = query.strip().lower()
    if not q:
        return list_memories()
    tokens = [t for t in q.split() if t]
    scored = []
    for m in load_all():
        hay = " ".join([m.get("title", ""), m.get("content", ""), m.get("category", ""), " ".join(m.get("tags", []))]).lower()
        score = sum(3 if t in m.get("title", "").lower() else (1 if t in hay else 0) for t in tokens)
        if score > 0:
            scored.append((score, m))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [m for _, m in scored]


def delete_memory(mem_id: str) -> bool:
    items = load_all()
    new_items = [m for m in items if m.get("id") != mem_id]
    if len(new_items) == len(items):
        return False
    save_all(new_items)
    return True


def export_markdown(out_path: Path | None = None) -> dict[str, Any]:
    items = load_all()
    lines = ["# AGENT_MEMORY.md — Shared AI Context", ""]
    for cat in CATEGORIES:
        group = [m for m in items if m.get("category") == cat]
        if not group:
            continue
        lines.append(f"## {cat.title()}")
        for m in group:
            tags = f" `{'` `'.join(m['tags'])}`" if m.get("tags") else ""
            lines.append(f"- **{m['title']}**: {m['content']}{tags}")
        lines.append("")
    md = "\n".join(lines).strip() + "\n"
    dest = out_path or EXPORT_FILE
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(md, encoding="utf-8")
    est_tokens = max(1, len(md) // 4)
    return {"path": str(dest), "count": len(items), "est_tokens": est_tokens, "markdown": md}


def get_stats() -> dict[str, Any]:
    items = load_all()
    counts = {c: sum(1 for m in items if m.get("category") == c) for c in CATEGORIES}
    size_bytes = DB_FILE.stat().st_size if DB_FILE.exists() else 0
    return {"total": len(items), "categories": counts, "db_bytes": size_bytes, "db_path": str(DB_FILE)}


def main() -> int:
    parser = argparse.ArgumentParser(description="agent-memory-os — Shared Memory for All AI Agents")
    sub = parser.add_subparsers(dest="cmd")

    pa = sub.add_parser("add", help="Add a memory record")
    pa.add_argument("title")
    pa.add_argument("content")
    pa.add_argument("--category", choices=list(CATEGORIES), default="notes")
    pa.add_argument("--tags", default="", help="Comma-separated tags")

    pl = sub.add_parser("list", help="List memories")
    pl.add_argument("--category", default="all")

    ps = sub.add_parser("search", help="Search memories")
    ps.add_argument("query")

    pd = sub.add_parser("delete", help="Delete a memory by ID")
    pd.add_argument("id")

    pe = sub.add_parser("export", help="Export compact AGENT_MEMORY.md")
    pe.add_argument("--out", default="")

    sub.add_parser("stats", help="Show memory stats")

    args = parser.parse_args()
    if args.cmd == "add":
        tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        print(json.dumps(add_memory(args.title, args.content, args.category, tags), indent=2, ensure_ascii=False))
    elif args.cmd == "list":
        print(json.dumps(list_memories(args.category), indent=2, ensure_ascii=False))
    elif args.cmd == "search":
        print(json.dumps(search_memories(args.query), indent=2, ensure_ascii=False))
    elif args.cmd == "delete":
        print(json.dumps({"deleted": delete_memory(args.id), "id": args.id}))
    elif args.cmd == "export":
        res = export_markdown(Path(args.out) if args.out else None)
        print(json.dumps({k: v for k, v in res.items() if k != "markdown"}, indent=2))
    elif args.cmd == "stats" or not args.cmd:
        print(json.dumps(get_stats(), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
