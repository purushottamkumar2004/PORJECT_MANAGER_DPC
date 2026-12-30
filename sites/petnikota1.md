# Petnikota1
## Summary
STATUS: new site, installation starting (2026-12-30). Target release: latest tag (v0.24 or newer).

## Hardware
| Item | Value |
|---|---|
| Server | host dpc-inspection-aditya-System-Product-Name, user dpc_inspection_aditya, motherboard ASUS PRIME X870-P WIFI, Ubuntu 22.04.5, Python 3.10.12, 916 GB NVMe (WD Blue SN5100, 826 GB free); GPU [fill in: no NVIDIA card visible on the PCI bus on 2026-12-29, only the processor's AMD graphics]; server IP on the 192.168.1.x port enp7s0f1: 192.168.1.16; internet over ppp0 |
| Cameras | [fill in: make (Basler / FLIR / iRayple), model, resolution, serials, IPs] |
| PLC | [fill in: type (Modbus TCP / S7), IP, light/cleaning/conveyor registers] |
| Wheels per revolution | [fill in: counted on site] |
| Motion | [fill in: LEFT and RIGHT direction (rtl / ltr)] |
| Plate | [fill in: installed yes/no; if no: cycle.reset_by wheel_count] |
| Database | [fill in: new DB name] |
| Model | Mahir_Bella_Tadipatri_Combined_Model (found on the server; class file dated Dec11; 13 classes; wheel_magnet yes, wheel_disc no, no dusty classes; names match the software, no label map needed). Not trained on Aditya images as far as its name says: to be tested on site |
| Mail | [fill in: sender type (Graph/SMTP), recipients; instant alarms on/off, daily report] |

## History
- 2026-12-30: installation planned.
- 2026-12-29: pre-checks: Ubuntu, disk, MySQL, Firefox, pylon (pypylon) and Spinnaker (PySpin) OK; torch 2.5.1+cu121 and detectron2 0.6 import. NOT OK: nvidia-smi cannot reach the driver (CUDA False); git installed later the same day (2.34.1). MVviewer (iRayple) SDK, install kit, model and defaults file not on the machine; no old INSIGHTZZ folder.
- 2026-12-29: read-only GitHub token stored on the server; install kit v0.24 ready in Documents/dpc_install with the combined model; no company defaults file (the installer will ask for the DB password, mail login to set later).

## Open
- BLOCKER: the server does not see an NVIDIA card (driver 580.196.07 is built and fine). PCI rescan found nothing (2026-12-29 15:55); the motherboard reports the main graphics slot PCIEX16(G5) as empty and only PCIEX16(G4)_2 in use (probably the network card). Look in the case: is a card fitted, seated and powered?
- Before handover: stop automatic driver/kernel updates (both were upgraded on 2026-12-22).
- Confirm the combined model is the right one for Aditya.
- Mail sender login (no company defaults file on the server).
- Collect the facts above before the install day.
