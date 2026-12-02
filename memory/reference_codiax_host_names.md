---
name: reference-codiax-host-names
description: Short host names (heineken, tuborg, ...) mean <name>.codiax; bare names don't resolve in DNS
metadata:
  type: reference
---

When Anders says a host name like `heineken` or `tuborg`, he means `heineken.codiax` / `tuborg.codiax` (internal). Bare names don't resolve; `*.codiax.se` points to the external WAN IP. Use the `.codiax` form for ssh without asking.

Related: [[codiax-tate-rig]], [[codiax-ci-runners-and-servers]], [[reference-tuborg-ssh-x11-gui]]
