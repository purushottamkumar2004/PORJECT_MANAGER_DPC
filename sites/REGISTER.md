# Site register (as of 2027-01-01)
One line per site; details in `sites/<site>.md`. Update the line whenever a site changes.

| Site | Status | Release | Cameras | PLC | Wheels/rev | Mail alarms | Open |
|---|---|---|---|---|---|---|---|
| [Tadipatri (line 4)](tadipatri.md) | running, new software | v0.19 (2026-12-22) | 2 x Basler | Modbus 192.168.1.5 | 198 | OFF since 2026-11-04 | client mail bolts 57/148/173; LEFT skidding angle_shadow -> angle; PLC alert 2026-12-15 |
| [Balaji](balaji.md) | install paused at model step (2026-12-05); old system running | - (target v0.13) | 2 x FLIR | [fill in] | [fill in] | old system | resume install |
| [Hirmi](hirmi.md) | running; model 2026.12.31 switched 2027-01-01, check pending | ffa569f (v0.25) | 2 x Basler 3088x2064 | Modbus 192.168.1.5 (assumed, not verified) | 216 (wheel_count reset) | sender not set | check model 2026.12.31; no plate class; PLC/mail/serials; kiosk; Learn now + commissioning |
| [Dhar](dhar.md) | wizard setup 2026-11-15; running old software | - | 2 x FLIR BFS-PGE-23S3C | Siemens S7 (not supported yet) | [fill in] | old system | S7 support, commissioning |
| [Narmada](narmada.md) | not installed: Ubuntu 20.04 | - | [fill in] | [fill in] | [fill in] | - | upgrade server to Ubuntu 22.04 |
| [Maihar](maihar.md) | production on old software | legacy | 2 x FLIR | Modbus 192.168.2.5 | 190 | old system | migrate to new software |
| [Rawan](rawan.md) | on hold (2026-12-21) | target v0.17+ | [fill in] | [fill in] | [fill in] | [fill in] | label map decision (dusty_bucket_clip), dpc_defaults.json, install |
| [Baga](baga.md) | old software, custom mail variant | legacy | [fill in] | [fill in] | [fill in] | custom | collect details |
| [Aditya](aditya.md) | not installed, BLOCKED: no NVIDIA card in the server (checked 2026-12-29) | - (kit v0.24 ready) | not recorded | not recorded | not recorded | not set | open the case / fit the GPU; camera, PLC and wheel facts; confirm the model; install |
| [Petnikota2](petnikota2.md) | new, server pre-checks OK (2026-12-30), not installed | - (target v0.24) | [fill in] (Basler expected, not confirmed) | [fill in] | [fill in] | not installed | slow internet; pypylon missing; camera, PLC, wheel count, model and mail facts; install |
| [Rajshree](rajshree.md) | installed 2026-12-31, running; commissioning open | v0.24 | 2 x Basler 2600x2128 | Modbus 192.168.1.5 | 231 (to confirm; reset by wheel count) | were ON 2027-01-01, to be switched off | RIGHT bolt check false alarms: model misses bolts, retrain; cleanup hangs at a start above 90 % disk; count check; mail recipients |
