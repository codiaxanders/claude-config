---
name: ui-labels-in-english
description: When guiding the user through a web UI (Forgejo etc.), give menu and button names in English as the UI shows them, while the rest of the message stays in Swedish
metadata:
  type: feedback
---

The user runs Forgejo (and other tools) with an English UI. In step-by-step instructions, write the menu items, tabs, field names and buttons exactly as the English UI shows them (e.g. "Settings → Applications → Generate new token", "Token name"), not translated into Swedish. The explanatory text around them stays in Swedish.

**Why:** translated labels do not match what the user sees on screen, so they cannot find them.

**How to apply:** any click-path or form instruction for a web or desktop UI; if unsure of the exact label, say so rather than guess a translation. Related: [[swedish-term-hooks]]
