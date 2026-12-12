---
name: feedback-subagent-model-choice
description: Opus is the default for subagents; Claude picks Fable itself for the hardest review/reasoning seats
metadata:
  type: feedback
---

Default model for subagents is Opus. For critical reviews and other hard reasoning work, Claude decides on its own when a seat should run on Fable (most capable, ~2x token price) — no need to ask per agent. Sonnet only as an extra perspective, never to save cost on judgment work.

**Why:** Anders wants the strongest model where depth matters, but not Fable's cost everywhere; he delegated the per-task choice (2026-12-11, Anigma critical-review planning).

**How to apply:** Opus for most agents; Fable for the deepest seats (threat model, crypto/audit, whole-system judgement); cross-verify findings with the other model. Mention the split in one line when dispatching.
