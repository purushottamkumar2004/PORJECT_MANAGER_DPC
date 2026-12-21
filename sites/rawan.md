# Rawan
## Summary
STATUS: new installation started 2026-12-21 with release v0.17.

## Hardware
| Item | Value |
|---|---|
| Server | HP Z2 Tower G9, host dpc-rawan, user dpc_rawan |
| Cameras | [fill in: make, serials, IPs, which is LEFT/RIGHT] |
| PLC | [fill in] |
| Wheels per revolution | [fill in] |
| Plate installed | [fill in] |
| Model | [fill in: package and version per side] |

## History
- 2026-12-21: server reaches GitHub (v0.17 = b85a70f); kit being prepared.

## Open
- ON HOLD 2026-12-21 (Hirmi first). Kit: install.sh, make_kit.sh, icon from v0.17 in ~/Documents/dpc_install; GitHub token stored; detectron2 0.6 + CUDA in the standard place. Model Rawan_31_Aug_Model (27 classes, two identical copies) needs a label map before zipping: magnet -> wheel_magnet, high_half_dusty_bucket_clip -> half_high_dusty_bucket_clip, dusty_bucket_clip -> ? (bucket_clip = checked, or high_dusty_bucket_clip = suppresses bolt missing: developer to decide). dpc_defaults.json not yet copied.
- Server check, kit (make_kit.sh), install, setup (Cameras, Model, Sides, PLC, Mail), commissioning.
