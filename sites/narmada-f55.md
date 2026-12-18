# Narmada F55
## Summary
STATUS: Old software running; new-software install blocked (server Ubuntu 20.04). (From the OneDrive sheets, 2026-12-18; not yet checked on site.)
Note: `narmada.md` describes a Narmada server (host dpcnarmada, Ubuntu 20.04) without saying which line. [fill in]

## Hardware
| Item | Value |
|---|---|
| Cameras | FLIR BFLY-PGE-31S4C + FLIR BFS-PGE-13Y3C |
| PLC | [fill in] |
| Wheels per revolution | 129 (DMS WHEEL_COUNT) |
| Server | Repo 'Narmada' server: Ubuntu 20.04 / Python 3.8 (line [fill in]) |
| Software | Old system |
| Model | Retrained 2026-11-30 |

## Features (source: ASU, DMS)
| Feature | Status |
|---|---|
| Starting-point plate | COMPLETE |
| Wheel magnets | COMPLETE |
| Wheel missing logic | COMPLETE |
| Wheel skidding logic | COMPLETE |
| Total wheel counter | COMPLETE |
| Immediate mail | COMPLETE |
| PDF report | COMPLETE |

## Remote access
Logins are kept in OneDrive `DPC_MASTER_SHEET.xlsx`, not here: AD row 7; NM row 7; WEB row 9 (narmada) (see knowledge/06_ONEDRIVE_SOURCES.md).

## Open
- Cable data-transfer issue, running at 3 fps; mail for new cable sent long ago
- Next: Upgrade server to Ubuntu 22.04, then install new software; chase new cable

## History
- 2026-12-18: file created from OneDrive sheets (REPO, ASU, DMS); timeline in `trackers/DPC_SITE_TRACKER.xlsx`, tab "Narmada F55".
