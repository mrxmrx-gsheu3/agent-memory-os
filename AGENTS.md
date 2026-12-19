# AGENTS.md — Agent Memory OS

You have access to `agent-memory-os`, a shared persistent local memory store for all AI agents (`~/.agent-memory-os/memories.json`).

## Standing Instructions
- Before asking repeated context questions, check local memories:
  - `python3 scripts/memory_os.py list`
  - `python3 scripts/memory_os.py search "<keyword>"`
- Save durable user preferences, project facts, and standing rules using:
  - `python3 scripts/memory_os.py add "<Title>" "<Content>" --category <profile|projects|rules|workflows|notes> --tags "tag1,tag2"`
- Refresh the compact Markdown briefing when major context changes:
  - `python3 scripts/memory_os.py export`
- Never store API keys, tokens, passwords, or private credentials in memory.
- In cloud chats without local filesystem access, use Mode 2: read any pasted `AGENT_MEMORY.md` and return structured updates for the user to save locally.
