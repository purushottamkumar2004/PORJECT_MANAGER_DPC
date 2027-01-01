# Aditya
This file is kept only by the SITE-aditya chat (rule of 2027-01-01). "Not recorded" = nobody has told us yet.
## Summary
STATUS (last check of the server: 2026-12-29 15:55): **not installed, BLOCKED**: the server sees no NVIDIA card. Install kit v0.24 is ready on the server. Next step: open the case and look for the card; then run the one-click installer.
Release: none installed; target v0.24 (latest tag on 2027-01-01) or newer.

## Hardware
| Item | Value |
|---|---|
| Server | host dpc-inspection-aditya-System-Product-Name, user dpc_inspection_aditya (kept, not renamed to dpc), motherboard ASUS PRIME X870-P WIFI, Ubuntu 22.04.5, Python 3.10.12, kernel 6.8.0-149 |
| GPU | **none visible** (2026-12-29): only the processor's AMD graphics. Main graphics slot PCIEX16(G5) reported empty; PCIEX16(G4)_2 in use (probably the network card, assumed). Driver 580.196.07 installed and built; Secure Boot off |
| Disk | one NVMe, WD Blue SN5100 1 TB: 916 GB, 826 GB free (2026-12-29) |
| Prepared software | torch 2.5.1+cu121, detectron2 0.6 (user install; ~/Documents/detectron2 holds only the install packages, the standard model config comes from the installed detectron2), pylon (pypylon), Spinnaker (PySpin), MySQL, Firefox, git 2.34.1. MVviewer (iRayple) not installed |
| Network | port enp7s0f1 = 192.168.1.16/24 (192.168.1.x = company camera/PLC network); internet over ppp0 |
| CAM1 = LEFT | not recorded: make, model, serial, IP, resolution, fps, exposure |
| CAM2 = RIGHT | not recorded: make, model, serial, IP, resolution, fps, exposure |
| PLC | not recorded: type (Modbus TCP / S7), IP, light / cleaning / conveyor registers |
| Kiosk | not installed yet ("Install DPC" icon is on the Desktop) |

## Machine
| Item | Value |
|---|---|
| Wheels per revolution (counted on site) | not recorded |
| total_wheel_count (setting) | not set |
| Motion LEFT / RIGHT | not recorded |
| Starting-point plate | not recorded (if none: cycle reset by wheel count) |

## Model
| Side | Name | Version | Classes | Label map | Switched |
|---|---|---|---|---|---|
| LEFT + RIGHT (planned) | Mahir_Bella_Tadipatri_Combined_Model (class file dated Dec11) | not packaged yet | 13: half_bottom_chain, bottom_chain_bolt_clip, wheel, bottom_chain_bolt, wheel_stand, wheel_bolt, nut_bolt, half_bucket_clip, bottom_chain, half_wheel, bucket_clip, plate, wheel_magnet | not needed | - |

The zip was already on the server (Desktop and Downloads). By its name it is not trained on Aditya images. No wheel_disc: skidding only by the magnet's up/down travel. No dusty classes: false "bolt missing" on dusty clips is possible.

## Settings that differ from the defaults
Nothing set yet (not installed). Planned: instant alarm mails off or to the developer only, daily report to the developer, until the client confirms.
| Setting | Value |
|---|---|
| Database | not created; name not recorded |
| Mail sender / recipients | not recorded; no company defaults file on the server |
| Skidding method, bolt check, auto-ROI, client UI port | not set |

## History
- 2026-12-22: Ubuntu upgraded the NVIDIA driver (580.178.04 to 580.196.07) and the kernel (to 6.8.0-149) on the server (from its package log).
- 2026-12-29: installation started. Pre-checks: Ubuntu, disk, MySQL, Firefox, pylon, Spinnaker, torch and detectron2 present; nvidia-smi fails and torch sees no GPU; git missing; no old INSIGHTZZ folder.
- 2026-12-29: cause found: no NVIDIA card on the PCI bus. Driver, kernel headers and Secure Boot are fine. Installation blocked.
- 2026-12-29: git 2.34.1 installed.
- 2026-12-29: combined model checked (13 classes) and repacked as ~/Documents/dpc_install/dpc_model.zip.
- 2026-12-29: read-only GitHub token stored on the server (first try refused, second works).
- 2026-12-29: install kit v0.24 completed in ~/Documents/dpc_install; only dpc_defaults.json missing (the installer then asks for the DB password).
- 2026-12-29: PCI rescan found no card; motherboard reports the main graphics slot empty. Message asking to check the case drafted for the developer (not confirmed as sent).
- 2026-12-29: developer asked for a cleaner of the image queue so the UI can run without inspection. Script given (~/dpc_tools/queue_cleaner.sh, run by cron every minute, idle while inspection runs); not confirmed as installed.
- 2027-01-01: this chat became the master for the Aditya documentation.

## Open
| What | Who | By when |
|---|---|---|
| **BLOCKER:** open the case: is an NVIDIA card fitted, seated and powered? If none: order one (standard 12 GB; 16 GB for high-resolution cameras) and check the power supply | developer / person at the server | not set |
| Decide: A) install by hand now without inspection, or B) wait for the card and use the one-click installer | developer | not set |
| Camera make and model (iRayple: the setup wizard cannot find them yet, and the capture was never run on a real one) | developer | before the install |
| PLC type, IP, registers (Siemens S7 is not supported yet) | developer / client PLC team | before the install |
| Wheels per revolution, motion per side, plate installed or not | developer / client mechanical team | before the install |
| Confirm that the combined model is the right one; then test it on Aditya images | developer | before the install |
| Mail sender login, recipients, database name | developer | at the install |
| Confirm whether the queue cleaner is installed; remove it and its cron line at commissioning | developer / SITE-aditya | commissioning |
| Stop automatic driver and kernel updates | SITE-aditya guides | before handover |
| Notes to send to DPC MASTER: a "no GPU" install mode (UI, cameras and PLC without inspection) if wanted for all sites; the installer's camera check knows only pylon and Spinnaker | SITE-aditya | after the A/B decision |
