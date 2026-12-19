---
name: agent-memory-os
description: Shared persistent local memory OS for all AI agents (Claude Code, Gemini CLI, Cursor, Windsurf, OpenAI Codex CLI, GitHub Copilot, Ollama, and Termux). Store, search, filter, delete, and export compact AGENT_MEMORY.md snapshots with zero mandatory dependencies and a live dark-mode Web UI (127.0.0.1:8822). Includes automatic Mode 2 cloud chat fallback.
---

# Agent Memory OS (`agent-memory-os`)

> **One brain, every AI agent.** Shared persistent local memory stored at `~/.agent-memory-os/memories.json` and exported as compact `~/.agent-memory-os/AGENT_MEMORY.md` so you never have to re-explain your stack, rules, projects, or preferences across sessions or tools.

**Zero mandatory dependencies** — pure Python 3 standard library.

---

## Mode 1 — Local / Termux / CLI Execution (Full Power)

When you have shell access (Claude Code, Gemini CLI, Codex CLI, Cursor, Windsurf, Termux, Linux, macOS, Windows):

```bash
# Add a memory (categories: profile | projects | rules | workflows | notes)
python3 scripts/memory_os.py add "GitHub Handle" "mrxmrx-gsheu3 (Starlake)" --category profile --tags "github,brand"

# List all memories or filter by category
python3 scripts/memory_os.py list
python3 scripts/memory_os.py list --category rules

# Search memories by keyword
python3 scripts/memory_os.py search "Starlake"

# Export compact Markdown snapshot for pasting or loading into any agent
python3 scripts/memory_os.py export
python3 scripts/memory_os.py export --out ./AGENT_MEMORY.md

# Show storage & category stats
python3 scripts/memory_os.py stats

# Delete a memory by ID
python3 scripts/memory_os.py delete <memory_id>

# Launch live dark-mode Neural Vault Web UI (http://127.0.0.1:8822)
python3 scripts/memory_ui.py --port 8822
```

### Termux 1-Tap Launch

```bash
bash termux_run.sh
```

### Agent Workflow Rules
1. At the start of a multi-step task, run `python3 scripts/memory_os.py search "<topic>"` or `list` to check existing user preferences, rules, and project context.
2. When the user shares a new enduring preference, rule, convention, or project decision, offer or store it cleanly via `memory_os.py add` under the matching category (`profile`, `projects`, `rules`, `workflows`, `notes`).
3. **Never** store secrets, passwords, API keys, tokens, or sensitive personal data in `memories.json` or `AGENT_MEMORY.md`.
4. Periodically run `python3 scripts/memory_os.py export` to refresh `~/.agent-memory-os/AGENT_MEMORY.md` for tools that load Markdown context.

---

## Mode 2 — Cloud Chat Fallback (Gemini / ChatGPT Web)

Cloud chat sandboxes cannot write to your local `~/.agent-memory-os/` directory or keep a live `127.0.0.1:8822` server running across sessions. When running inside a cloud chat without local shell access:
1. Do **not** claim that memories were persisted to disk or installed locally.
2. Ask the user to paste their latest `AGENT_MEMORY.md` snapshot (or summarize the key facts directly in chat).
3. Organize any new facts to remember in a clean copy-paste Markdown block matching the 5 categories (`profile`, `projects`, `rules`, `workflows`, `notes`) so the user can save or add them locally with `memory_os.py add`.
4. Never invent past memories that are not present in the current chat or pasted snapshot.

---

## Categories Reference

| Category | Purpose |
| :--- | :--- |
| `profile` | Core identity, roles, stack, handles, language preferences |
| `projects` | Active repositories, ports, architecture decisions, URLs |
| `rules` | Standing constraints, formatting rules, coding standards |
| `workflows` | Repeatable commands, deploy steps, debugging playbooks |
| `notes` | Quick technical notes and references |

---

*Copyright (c) 2026 Starlake (`mrxmrx-gsheu3`) — MIT License.*
