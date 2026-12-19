# GitHub Copilot Instructions — Agent Memory OS

When working inside or alongside this repository:
- Rely on Python 3 standard library only (`scripts/memory_os.py` and `scripts/memory_ui.py`). Do not introduce mandatory pip packages.
- Local data lives in `~/.agent-memory-os/memories.json`; Markdown export lives in `~/.agent-memory-os/AGENT_MEMORY.md`.
- Supported categories: `profile`, `projects`, `rules`, `workflows`, `notes`.
- Default Web UI bind address: `http://127.0.0.1:8822` (loopback only for local privacy).
- Never persist secrets or tokens in memory records.
