<div dir="rtl" align="center">
  <img src="./assets/banner.jpg" alt="Agent Memory OS — Starlake" width="100%" />

  # 🧠 Agent Memory OS (`agent-memory-os`)

  **عقل واحد، لكل وكلاء الذكاء الاصطناعي.**  
  نظام ذاكرة محلية مشتركة ودائمة يعمل مع Claude Code وGemini CLI وCursor وWindsurf وOpenAI Codex CLI وGitHub Copilot وOllama وTermux — **بدون أي مكتبات خارجية**، مع واجهة ويب داكنة (`127.0.0.1:8822`).

  [English](./README.md) • [العربية](./README.ar.md)

  ![Zero Dependencies](https://img.shields.io/badge/deps-zero_mandatory-14b8a6?style=for-the-badge)
  ![Python](https://img.shields.io/badge/Python-3.9%2B-0f172a?style=for-the-badge&logo=python&logoColor=14b8a6)
  ![Web UI](https://img.shields.io/badge/Web_UI-127.0.0.1%3A8822-14b8a6?style=for-the-badge)
  ![License](https://img.shields.io/badge/License-MIT-0f172a?style=for-the-badge)
</div>

<div dir="rtl">

---

## ✨ ليش Agent Memory OS؟

كل أداة ذكاء اصطناعي تنسى مشروعك وقواعدك ومنافذك وأسلوبك مع كل جلسة جديدة.  
**Agent Memory OS** يحفظ ذاكرتك في ملف محلي واحد نظيف على جهازك (`~/.agent-memory-os/memories.json`)، ويصدّر لك ملخصاً مضغوطاً (`~/.agent-memory-os/AGENT_MEMORY.md`) تقدر تشاركه مع أي وكيل أو شات في ثوانٍ.

- **محلي بالكامل وخاص** — يشتغل على `127.0.0.1:8822` بدون سيرفرات خارجية أو تتبع.
- **بدون مكتبات إضافية** — بايثون 3 القياسية فقط، خفيف وسريع على **Termux** وLinux وmacOS وWindows.
- **5 تصنيفات منظمة** — `profile` و`projects` و`rules` و`workflows` و`notes`.
- **بحث فوري وفلترة** — بالعنوان والمحتوى والوسوم (`tags`).
- **واجهة Neural Vault داكنة** — أضف، ابحث، احذف، وصدّر `AGENT_MEMORY.md` من المتصفح مباشرة.
- **جاهز لكل الوكلاء** — يضم `SKILL.md` و`AGENTS.md` و`CHAT_PROMPT.txt` وقواعد Cursor وWindsurf وGitHub Copilot.

---

## 🏗️ المعمارية

<img src="./assets/architecture.jpg" alt="معمارية Agent Memory OS" width="100%" />

---

## 🖥️ معاينة الواجهة

<img src="./assets/preview.jpg" alt="معاينة واجهة Agent Memory OS" width="100%" />

---

## 🚀 التشغيل السريع

### 1. التثبيت

</div>

```bash
git clone https://github.com/mrxmrx-gsheu3/agent-memory-os.git
cd agent-memory-os
bash install.sh
```

<div dir="rtl">

### 2. أوامر السطر البرمجي (CLI)

</div>

```bash
# إضافة ذاكرة جديدة
python3 scripts/memory_os.py add "الهوية" "Starlake — مهارات وكلاء ذكاء اصطناعي" --category profile --tags "starlake,brand"

# عرض الكل أو فلترة بالتصنيف
python3 scripts/memory_os.py list
python3 scripts/memory_os.py list --category rules

# البحث بالكلمة المفتاحية
python3 scripts/memory_os.py search "Starlake"

# تصدير ملف AGENT_MEMORY.md المضغوط
python3 scripts/memory_os.py export
python3 scripts/memory_os.py export --out ./AGENT_MEMORY.md

# عرض الإحصائيات
python3 scripts/memory_os.py stats

# حذف ذاكرة برقمها
python3 scripts/memory_os.py delete <memory_id>
```

<div dir="rtl">

### 3. تشغيل الواجهة الحية (`127.0.0.1:8822`)

</div>

```bash
bash termux_run.sh
```

<div dir="rtl">

افتح `http://127.0.0.1:8822` في متصفحك.

---

## ☁️ الوضع الثاني (Mode 2) — الشات السحابي

محادثات الويب (Gemini / ChatGPT) ما تقدر توصل لملف `~/.agent-memory-os/` المحلي أو تشغل سيرفر دائم. استخدم `CHAT_PROMPT.txt` والصق نسخة من `AGENT_MEMORY.md` عشان المساعد يلتزم بقواعدك ويعطيك أوامر `memory_os.py add` جاهزة للحفظ المحلي.

---

## 🛡️ تنبيه أمان

لا تحفظ أبداً كلمات مرور أو مفاتيح API أو توكنات سرية داخل `memories.json` أو `AGENT_MEMORY.md`.

---

## 📄 الرخصة

رخصة MIT — **© 2026 Starlake (`mrxmrx-gsheu3`). جميع الحقوق محفوظة.**

</div>
