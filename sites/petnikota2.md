# Petnikota2
## Summary
STATUS: new site, installation starting (2026-12-30). Target release: v0.24 (latest tag on GitHub 2026-12-30; v0.25 is not tagged yet).

## Hardware
| Item | Value |
|---|---|
| Server | HP Z2 Tower G9, host DPC-HP-Z2-Tower-G9-Workstation-Desktop-PC, user dpc_inspection_petnikota-2; eno1 192.168.1.10/24 (camera/PLC network range); internet through a USB dongle that works as a router (enxac0033aa9633, 192.168.100.100/24); NVIDIA RTX 2000 Ada 16 GB (driver 580.173.02); 938 GB NVMe, 853 GB free; Ubuntu 22.04.5, Python 3.10.12 |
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
- 2026-12-30: internet works through the dongle (ping 8.8.8.8: 0 % loss, slow: 267-537 ms).
- 2026-12-30: pre-checks OK: GPU, disk, torch 2.5.1+cu121 with CUDA, detectron2 0.6 (pip package in ~/.local, not in ~/Documents/detectron2), MySQL, Firefox, git; no old INSIGHTZZ folder. pylon Viewer is installed (seen on the screen), but its Python part pypylon is missing; no Spinnaker/PySpin, no MVviewer.

## Open
- Install pypylon (the installer stops without a camera SDK in Python); confirm both cameras are Basler.
- Collect the facts above before the install.
