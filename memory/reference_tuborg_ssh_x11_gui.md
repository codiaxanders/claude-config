---
name: reference-tuborg-ssh-x11-gui
description: tuborg is headless; GUI apps over ssh -X from erdinger were slow, fixed in tuborg ~/.bashrc
metadata:
  type: reference
---

tuborg has no local graphical session; Anders runs GUI apps there via `ssh -X` from erdinger.

Fixes in tuborg `~/.bashrc` (SSH-only blocks), 2026-11-19:
- `systemctl --user mask --runtime xdg-desktop-portal.service` when the user manager has no DISPLAY. Portal activation otherwise hangs D-Bus 25 s (meld 26 s → 1.2 s). Drop-in Condition/ExecStartPre did NOT help: dbus-daemon only fails fast on a masked unit.
- `XDG_CURRENT_DESKTOP=X-Generic`: xdg-utils otherwise probes `xprop -root` (~3 s per call over the tunnel, 3× per xdg-open).

Do NOT use `DBUS_SESSION_BUS_ADDRESS=disabled:`: it breaks snap apps ("cannot track application process") and dconf writes.

Git: `diff.tool`/`merge.tool` = meld, `difftool.prompt=false` in global gitconfig.
