---
description: List Claude Code sessions on all hosts and offer to restart the ones that died with a reboot or a dropped connection.
allowed-tools: Bash(~/.local/bin/cs-list *), Bash(cs-list *)
---

1. Run `cs-list` (`~/.local/bin/cs-list` if it is not on PATH). It asks
   every host in session-hosts over ssh; a host that does not answer is
   reported on stderr and skipped. ssh may ask for 1Password approval:
   say so if a host seems to hang.
2. Show the result as a short table: state, name, last activity and what
   the session was doing (title or last prompt). Dead sessions first.
   Mention hosts that did not answer (VPN down, host off).
3. If there are dead sessions, ask which to restart: all, some by name,
   or none. Do not restart without an answer.
4. Restart with `cs-list --restore [NAME...]`. Each comes back in a
   detached screen on its own host with Remote Control on, under the same
   name, so it shows up in the Claude app. Report what was restarted and
   what failed.
