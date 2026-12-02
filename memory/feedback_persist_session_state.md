---
name: feedback-persist-session-state
description: For long investigations, keep findings, scripts and results on disk outside /tmp so a dropped session loses nothing
metadata:
  type: feedback
---

When a session may end (Anders' pod/session time running out), Anders wants everything that only lives in the conversation or in the /tmp scratchpad written to persistent files on the computer: findings, test results, commands, scripts, patches, logs and next steps.

**Why:** the session can stop suddenly. The scratchpad under /tmp and the conversation context are then lost, and the work has to be redone.

**How to apply:** during long debugging or test campaigns, keep a notes file plus copies of scripts, patches and raw results in a persistent directory (outside the repo when the project is in stealth mode, e.g. a sibling directory), and point to it from project memory. Update it as results come in, not only at the end. Never copy credential helper files there.
