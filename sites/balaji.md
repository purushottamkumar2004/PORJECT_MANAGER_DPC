# Balaji
## Summary
STATUS: new-software install **paused at the Model step** (2026-12-05). The old system in ~/Insightzz keeps running (LeftAlgorithm, DualFlirCam, Balaji_UI, MailModule, NewDataSync, delete_script, uptime, db_backup).

## Hardware
| Item | Value |
|---|---|
| Server | user balaji-dpc, Ubuntu 22.04.3, Python 3.10, NVIDIA RTX 3060 |
| detectron2 | at ~/detectron2 (not the standard ~/Documents/detectron2) |
| Cameras | 2 x FLIR (old program DualFlirCam.py holds them) |
| PLC | [fill in] |
| Wheels per revolution | [fill in] |

## History
- 2026-12-05: install test with v0.9.2: icon opened in the text editor (fixed), trained model config from a newer detectron2 would not load (fixed in v0.10: model kit = .pth + classes.json only). Install paused: service disabled, kiosk autostart renamed .off.

## Open / next
- Resume with v0.13: copy install.sh and make_kit.sh from v0.13, kit zip = model_final.pth + classes.json, run make_kit.sh, rename ~/.config/autostart/dpc-kiosk.desktop.off back, double-click Install DPC.
- At the Cameras step stop DualFlirCam.py and LeftAlgorithm.py.

## From the OneDrive sheets (2026-12-18)
- OneDrive `WHEEL_COUNT`: 198 (marked Done). [confirm, then fill Wheels per revolution]
- OneDrive: cameras 2 x FLIR Blackfly S BFS-PGE-23S3C; plate COMPLETE (wrong: no starting point, Purushottam 2026-12-18), magnets PENDING; object shadow on the view (mail sent, waiting for shutdown).
- Remote access logins: OneDrive `DPC_MASTER_SHEET.xlsx`, AD row 5; NM row 4; WEB row 10 (see knowledge/06_ONEDRIVE_SOURCES.md). Not copied here.
- 2026-12-18: no starting point (plate) installed (Purushottam).
