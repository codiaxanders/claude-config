---
name: imx-rescue-station
description: BBB at home that rescues i.MX boards stuck in USB serial download mode via uuu over SSH
metadata:
  type: reference
---

A BeagleBone Black "i.MX rescue station" runs NXP `uuu` for boards that only answer in USB serial download mode (installed 2026-11-28 on the home LAN, DHCP).

- Reach it with `ssh rescue@imx-rescue-station.local` (login in the repo README), then start with `rescue guide` and `rescue status`.
- Repo: `/mnt/m2_1/anders/cdx/forgejo/anders/imx-rescue-station` (forgejo `anders/imx-rescue-station`); README covers first install and RAUC updates.
- The board has no serial console; the SD installer answers as `imx-rescue-station-installer.local`.
