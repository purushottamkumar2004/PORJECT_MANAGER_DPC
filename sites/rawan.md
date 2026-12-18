# Rawan
## Summary
STATUS: Old system running; wheel skidding logic in progress. (From the OneDrive sheets, 2026-12-18; not yet checked on site.)

## Hardware
| Item | Value |
|---|---|
| Cameras | 2 x FLIR BFS-PGE-13Y3C |
| PLC | [fill in] |
| Wheels per revolution | 462 (DMS WHEEL_COUNT) |
| Server | [fill in] |
| Software | Old system (not in repo register) [confirm] |
| Model | [fill in] |

## Features (source: ASU, DMS)
| Feature | Status |
|---|---|
| Starting-point plate | COMPLETE |
| Wheel magnets | COMPLETE |
| Wheel missing logic | COMPLETE |
| Wheel skidding logic | IN PROCESS |
| Total wheel counter | COMPLETE |
| Immediate mail | PENDING |
| PDF report | COMPLETE |

## Remote access
Logins are kept in OneDrive `DPC_MASTER_SHEET.xlsx`, not here: AD row 12; NM row 11; WEB row 6 (see knowledge/06_ONEDRIVE_SOURCES.md).

## Open
- Model misses nut-bolt missing: retraining (3510 labels, Dec 18)
- Next: Finish wheel skidding logic (see Book 11 timeline below); retrain nut-bolt model

## History
- 2026-12-18: file created from OneDrive sheets (ASU, DMS, B11); timeline in `trackers/DPC_SITE_TRACKER.xlsx`, tab "Rawan".

## Wheel skidding logic timeline (Book 11.xlsx, Aug 2026)
| Sr | Step | Date | Status | Remark |
|---|---|---|---|---|
| 1 | DATA COLLECTION | 5/8/2026 | COMPLETE |  |
| 2 | DATA ANNOTATION | 14/8/2026 | IN_PROGRESS |  |
| 3 | MODEL TRAINING | 14/8/2026 | PENDING |  |
| 4 | MODEL TESTING | 17/8/2026 | PENDING |  |
| 5 | FIRST MODEL DEPLOYMENT | 18/8/2026 | PENDING | If detection is weak, more training on diverse data (magnet is a small object). |
| 6 | LOGIC INTERNAL TESTING | 22/8/2026 | PENDING | Visualise output for several days; verify every defect. |
| 7 | FINAL DEPLOYMENT | 23/8/2026 | PENDING | If false positives come, more training. |
| 8 | LIVE ON PRODUCTION TESTING WITH CLIENT | 25/8/2026 | PENDING | Create the real test case and validate it thoroughly. |
| 9 | FINAL DEPLOYMENT | 28/8/2026 | PENDING | After testing passes, finalise and deploy the logic. |
