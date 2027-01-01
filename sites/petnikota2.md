# Petnikota2
## Summary
STATUS: new site, nothing installed yet (last site work recorded 2026-12-30). Server pre-checks OK. Target release: v0.24 (latest tag on GitHub, checked 2027-01-01). Next step: measure the internet speed, install pypylon, find the cameras and test the PLC address.
Site master: chat SITE-petnikota2 (keeps this file and the REGISTER line, rule of 2027-01-01).

## Hardware
| Item | Value |
|---|---|
| Server | HP Z2 Tower G9, host DPC-HP-Z2-Tower-G9-Workstation-Desktop-PC, user dpc_inspection_petnikota-2; Ubuntu 22.04.5, Python 3.10.12; RAM [fill in] |
| GPU | NVIDIA RTX 2000 Ada Generation, 16 GB (16380 MiB), driver 580.173.02 |
| Disk | 1 x NVMe SK hynix PVC10, 938 GB, 853 GB free (2026-12-30) |
| Prepared software | torch 2.5.1+cu121 with CUDA, detectron2 0.6 (pip package in ~/.local; no ~/Documents/detectron2), MySQL running, Firefox, Chrome, git, pylon Viewer. Missing: pypylon. PySpin and MVviewer not installed (needed only for FLIR / iRayple) |
| Cameras | expected 2 x Basler (assumed: pylon Viewer is on the server; not confirmed). CAM1 = LEFT: [fill in: model, serial, IP, resolution, fps, exposure]; CAM2 = RIGHT: [fill in: same] |
| PLC | [fill in: type, IP, registers used]. Standard to test first: Modbus TCP 192.168.1.5:502, light 4109, cleaning 4106, conveyor status 4098 |
| Network | eno1 192.168.1.10/24 (camera/PLC range, no gateway); internet through a USB dongle that works as a router: enxac0033aa9633 192.168.100.100/24, gateway and settings page 192.168.100.1, Airtel, LTE band 8 on 2026-12-30. No address clash with the camera network. Remote access: AnyDesk |
| Kiosk | not installed yet |

## Machine
| Item | Value |
|---|---|
| Wheels per revolution | [fill in: counted on site]; total_wheel_count [not set] |
| Motion | LEFT [fill in: rtl / ltr], RIGHT [fill in: rtl / ltr] |
| Plate / cycle reset | [fill in: plate on the chain yes/no, and has the model a plate class; if either is no: cycle.reset_by wheel_count] |

## Model
| Side | Name, version | Classes | Label map | Switched |
|---|---|---|---|---|
| LEFT | [fill in] | [fill in: wheel_magnet, wheel_disc, plate present?] | [fill in] | - |
| RIGHT | [fill in] | [fill in: wheel_magnet, wheel_disc, plate present?] | [fill in] | - |

## Settings that differ from the defaults
None yet (not installed).
| Item | Value |
|---|---|
| Database | [fill in: made from the site name by the installer] |
| Skidding method LEFT / RIGHT | [not set] |
| Bolt check method, revolutions | [not set] |
| Auto-ROI | [not learned] |
| Mail | [fill in: sender type (Graph/SMTP), recipients; instant alarms on/off, daily report on/off] |
| Client UI | [not installed; standard port 8090] |

## History
- 2026-12-30: installation planned. Site first recorded as Petnikota1, renamed Petnikota2 the same day (developer). This file was first created as a copy of aditya.md; Aditya's server, model, pre-check results and blocker were removed (not facts of this site).
- 2026-12-30: internet works through the dongle (ping 8.8.8.8: 0 % loss, slow: 267-537 ms). No SIM modem in Ubuntu: roaming, band and APN are set only on the dongle's own page. The page shows "connected"; whether the SIM is roaming is not known.
- 2026-12-30: pre-checks OK: GPU, disk, torch with CUDA, detectron2, MySQL, Firefox, git; no old INSIGHTZZ folder, no dpc-supervisor service. pylon Viewer is installed (seen on the screen), but its Python part pypylon is missing.
- 2026-12-30: developer reports the internet as very slow. Advice given: move the dongle on a USB extension, try band 3/40 or LTE only (someone at the server, AnyDesk drops), try another SIM. Speed test and pypylon + camera + PLC check given; no result received yet.
- 2027-01-01: this chat became the site master; file brought to the full layout.

## Open
| What | Who | When |
|---|---|---|
| Internet speed: run the test block, then decide on dongle place / band / SIM | developer, with a person on site for band changes | before the downloads |
| Install pypylon (about 89 MB); confirm make, model, serial, IP of both cameras | developer | before the install (the installer stops without a camera SDK) |
| PLC: ping and port 502 at 192.168.1.5; registers to confirm with the client's PLC team | developer | before the install |
| detectron2 standard config file: check it is inside the pip package | developer | before the install |
| Model: ready or not, classes, label map; else inspections off + drain_inf.py | developer | before the install |
| Site name spelling: Petnikota (used here and in the server user) or Pitnikota (AnyDesk label); site id and database name are fixed after the setup | developer | before the install |
| Wheels per revolution, motion per side, plate | developer / site | before the install |
| Mail: sender, recipients, instant alarms and daily report on/off; company defaults file by USB | developer | at the Mail step |
| Old capture or inspection programs: check again that none run (that line of the pre-check was cut when pasted) | developer | before the Cameras step |

## Known from other sites, to apply here
- Rajshree (v0.24, same server type and same pip detectron2): the installer stopped at the model step without a reason because of a Python warning; run the installer with PYTHONWARNINGS=ignore (that run only). It also passes a damaged pymysql as OK: test pymysql.connect first.
- Rajshree: raw images kept 24 h filled a 938 GB disk with two 5 MP cameras; set cleanup.raw_image_hours from the real image size right after the setup.
- Rajshree / Tadipatri: check after the install that the client UI (port 8090) is switched on.
