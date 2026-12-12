---
name: feedback-split-agent-work
description: Split large agent work into sequential chunks with fresh agents and a written handover, to save tokens without losing quality
metadata:
  type: feedback
---

Before dispatching any larger package (or when a new one appears), ask whether it can be split into sequential parts run by fresh agents with a written handover (ledger file + handover notes), and do so when quality is not affected. Typical cut: stop at a clean task boundary (committed, affected tests green, ruff/mypy clean), new agent continues from that commit; only the last part runs full verification.

**Why:** In Anigma B3 (13 tasks) splitting after task 6 kept the total around 660k tokens instead of an estimated 0.8–1.5M, because context grows per task and later tasks re-read everything. Anders wants this as the default working method so nothing burns more tokens than needed.

**How to apply:** For every remaining or new package, state the planned split (and estimated tokens) when proposing it; keep chunks of roughly 4–7 tasks; persist a ledger outside the worktree; brief the next agent with interfaces and rulings, not history. Related: [[feedback-subagent-model-choice]], [[feedback-limit-parallel-agents]].
