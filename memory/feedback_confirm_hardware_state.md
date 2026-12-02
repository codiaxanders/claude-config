---
name: feedback-confirm-hardware-state
description: Before rebooting/driving a lab board, confirm the physical state (card inserted, switches set) — "written" does not mean "inserted"
metadata:
  type: feedback
---

When Anders reports a step on physical hardware, act only on exactly what he said.
"Kortet är skrivet" (SD card written) does not mean it is inserted in the board, and
he rejected a reboot I started on that assumption. He also often does serial-console
and destructive steps himself (running a rescue script, dd to eMMC) and tells me
afterwards.

**Why:** Rebooting or writing on a board in the wrong physical state wastes a test
cycle or interferes with what he is doing at the console.

**How to apply:** Before power-cycling, rebooting or running destructive commands on a
lab board, check that the needed physical step (card inserted, switches set) was
explicitly confirmed; otherwise ask in one line. Offer to do console steps, but accept
when he says he does them himself. See [[codiax-tate-rig]].
