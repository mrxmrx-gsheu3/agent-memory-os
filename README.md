<div align="center">
  <img src="./assets/banner.jpg" alt="Agent Memory OS — Starlake" width="100%" />

  # 🧠 Agent Memory OS (`agent-memory-os`)

  **One brain, every AI agent.**  
  Shared persistent local memory OS for Claude Code, Gemini CLI, Cursor, Windsurf, OpenAI Codex CLI, GitHub Copilot, Ollama & Termux — zero mandatory dependencies, pure Python 3 stdlib, and a dark-mode Neural Vault Web UI.

  [English](./README.md) • [العربية](./README.ar.md)

  ![Zero Dependencies](https://img.shields.io/badge/deps-zero_mandatory-14b8a6?style=for-the-badge)
  ![Python](https://img.shields.io/badge/Python-3.9%2B-0f172a?style=for-the-badge&logo=python&logoColor=14b8a6)
  ![Web UI](https://img.shields.io/badge/Web_UI-127.0.0.1%3A8822-14b8a6?style=for-the-badge)
  ![License](https://img.shields.io/badge/License-MIT-0f172a?style=for-the-badge)
</div>

---

## ✨ Why Agent Memory OS?

Every AI tool forgets your stack, ports, naming rules, and active projects between sessions. **Agent Memory OS** keeps a single clean JSON store on your machine (`~/.agent-memory-os/memories.json`) and exports a compact Markdown briefing (`~/.agent-memory-os/AGENT_MEMORY.md`) that every agent can read and update.

- **Local-First & Private** — Runs 100% locally on loopback (`127.0.0.1:8822`), no cloud account, no telemetry.
- **Zero Mandatory Dependencies** — Pure Python 3 standard library. Works cleanly on Android **Termux**, Linux, macOS, and Windows.
- **5 Structured Categories** — `profile`, `projects`, `rules`, `workflows`, `notes`.
- **Instant Keyword Search & Filter** — Search across titles, contents, and tags.
- **Live Neural Vault Web UI** — Add, filter, search, delete, and export `AGENT_MEMORY.md` directly from your browser.
- **Cross-Agent Rule Packs Included** — Ready-to-use `SKILL.md`, `AGENTS.md`, `CHAT_PROMPT.txt`, Cursor `.mdc`, Windsurf rule, and GitHub Copilot instructions.

---

## 🏗️ Architecture

![Agent Memory OS Architecture](./assets/architecture.jpg)

---

## 🖥️ Neural Vault Web UI Preview

![Agent Memory OS Web UI Preview](./assets/preview.jpg)

---

## 🚀 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/mrxmrx-gsheu3/agent-memory-os.git
cd agent-memory-os
bash install.sh
```

Windows (PowerShell):

```powershell
.\install.ps1
```

### 2. CLI Commands

```bash
# Add a memory
python3 scripts/memory_os.py add "Brand" "Starlake — zero-bloat AI Agent Skills" --category profile --tags "starlake,brand"

# List all or filter by category
python3 scripts/memory_os.py list
python3 scripts/memory_os.py list --category rules

# Search memories
python3 scripts/memory_os.py search "Starlake"

# Export compact AGENT_MEMORY.md
python3 scripts/memory_os.py export
python3 scripts/memory_os.py export --out ./AGENT_MEMORY.md

# View stats
python3 scripts/memory_os.py stats

# Delete a memory by ID
python3 scripts/memory_os.py delete <memory_id>
```

### 3. Launch Live Web UI (`127.0.0.1:8822`)

```bash
python3 scripts/memory_ui.py --port 8822
```

Or on Termux:

```bash
bash termux_run.sh
```

Open `http://127.0.0.1:8822` in your browser.

---

## ☁️ Mode 2 — Cloud Chat Fallback (Gemini / ChatGPT Web)

Cloud web chats cannot access your local `~/.agent-memory-os/` folder or keep a local HTTP server running. Use `CHAT_PROMPT.txt` and paste your latest `AGENT_MEMORY.md` snapshot so the assistant respects your rules and outputs copy-paste `memory_os.py add` commands for anything new.

---

## 🛡️ Safety Rule

Never store passwords, API keys, private tokens, or sensitive personal data inside `memories.json` or `AGENT_MEMORY.md`.

---

## 📄 License

MIT License — **© 2026 Starlake (`mrxmrx-gsheu3`). All rights reserved.**
