#!/usr/bin/env python3
"""
memory_ui.py — Zero-dependency Dark-Mode Web UI for agent-memory-os.
Default binding: http://127.0.0.1:8822
Copyright (c) 2026 Starlake (mrxmrx-gsheu3) — MIT License.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import memory_os as mo  # noqa: E402

UI_FILE = ROOT / "ui" / "index.html"


class Handler(BaseHTTPRequestHandler):
    def _json(self, obj: object, code: int = 200) -> None:
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _body(self) -> dict:
        n = int(self.headers.get("Content-Length", "0") or 0)
        return json.loads(self.rfile.read(n).decode("utf-8", errors="replace")) if n else {}

    def do_GET(self) -> None:
        p = urllib.parse.urlparse(self.path)
        if p.path in ("/", "/index.html"):
            data = UI_FILE.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return
        if p.path == "/api/memories":
            q = urllib.parse.parse_qs(p.query)
            query = q.get("q", [""])[0]
            cat = q.get("cat", ["all"])[0]
            items = mo.search_memories(query) if query else mo.list_memories(cat)
            self._json({"items": items, "stats": mo.get_stats()})
            return
        if p.path == "/api/export":
            self._json(mo.export_markdown())
            return
        self._json({"error": "Not found"}, 404)

    def do_POST(self) -> None:
        try:
            body = self._body()
            if self.path == "/api/add":
                tags = [t.strip() for t in str(body.get("tags", "")).split(",") if t.strip()]
                rec = mo.add_memory(body.get("title", ""), body.get("content", ""), body.get("category", "notes"), tags)
                self._json(rec, 201)
                return
            if self.path == "/api/delete":
                self._json({"deleted": mo.delete_memory(str(body.get("id", "")))})
                return
            self._json({"error": "Not found"}, 404)
        except Exception as e:
            self._json({"error": str(e)}, 400)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> int:
    parser = argparse.ArgumentParser(description="Start agent-memory-os Web UI")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8822)
    args = parser.parse_args()
    srv = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"agent-memory-os UI running at: http://{args.host}:{args.port}")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Memory UI.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
