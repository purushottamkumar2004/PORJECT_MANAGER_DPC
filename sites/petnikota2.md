# Petnikota2
## Summary
STATUS: new site, installation starting (2026-12-30). Target release: v0.24 (latest tag on GitHub 2026-12-30; v0.25 is not tagged yet).

## Hardware
| Item | Value |
|---|---|
| Server | [fill in: host, user (recommended: dpc), GPU model/memory, disk, IPs] |
| Cameras | [fill in: make (Basler / FLIR / iRayple), model, resolution, serials, IPs] |
| PLC | [fill in: type (Modbus TCP / S7), IP, light/cleaning/conveyor registers] |
| Wheels per revolution | [fill in: counted on site] |
| Motion | [fill in: LEFT and RIGHT direction (rtl / ltr)] |
| Plate | [fill in: installed yes/no; if no: cycle.reset_by wheel_count] |
| Database | [fill in: new DB name] |
| Model | [fill in: ready yes/no, name, classes, wheel_magnet / wheel_disc present, label map needed] |
| Mail | [fill in: sender type (Graph/SMTP), recipients; instant alarms on/off, daily report] |

## History
- 2026-12-30: installation planned. Site first recorded as Petnikota1, renamed Petnikota2 the same day (developer). This file was first created as a copy of aditya.md; Aditya's server, model, pre-check results and blocker were removed (not facts of this site).

## Open
- Pre-checks on the server (Ubuntu, GPU, disk, camera SDK, detectron2, MySQL).
- Collect the facts above before the install.
