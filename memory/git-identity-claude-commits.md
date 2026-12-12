---
name: git-identity-claude-commits
description: Commits made from Claude chat show up as Claude <claude@codiax.se>; check for and fix them, starting with atlas-2-docs
metadata:
  type: feedback
---

Commits made from a Claude chat session (not Claude Code on Anders' machines) get
the identity `Claude <claude@codiax.se>` as author and committer. Anders wants
every commit to show `Anders Törnqvist <anders.tornqvist@codiax.se>` (lower case).

**Why:** the history should show Anders as the one who committed (decided 2026-12-11;
atlas-2-docs had 36 such commits on main and develop2).

**How to apply:** when working in atlas-2-docs (github.com:codiaxanders/atlas-2-docs),
early in the session run
`git fetch && git log --all --format='%h %ae %ce %s' | grep -i claude@codiax.se`.
If new ones have come in, tell Anders and offer to rewrite them to his identity
(history rewrite and force push need his go each time, see [[never-auto-commit-or-push]]).
Do the same check in other repos when Claude chat may have committed there.
