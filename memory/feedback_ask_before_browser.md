---
name: feedback-ask-before-browser
description: Always ask before using Anders's Chromium/Chrome browser (claude-in-chrome tools), even just to read a page
metadata:
  type: feedback
---

Never open, read or act in Anders's Chromium (claude-in-chrome tools) on my own initiative. When I see a need for it, ask first and wait for a yes. Permission is per session; one session's yes does not carry over.

**Why:** On 2026-11-29 I opened his Chromium unasked to read Forgejo CI pages (run #189 for atlas-demo). He often does want me to use it, but it is his browser and logged-in session, and he wants to decide each time.

**How to apply:** Before any mcp__claude-in-chrome__* call, check whether he has allowed browser use in this session. If not, say why I need it (e.g. "Forgejo CI needs a login; may I look in your Chromium?") and offer alternatives (he checks himself, API token). Related: [[codiax-ci-runners-and-servers]].
