# 06. OneDrive sheets and the site tracker

The team keeps its working sheets in Purushottam's OneDrive root (Microsoft 365). Read them through the
Microsoft 365 connector; **never edit them** unless asked. As of 2026-12-18:

| File | What it holds | Useful tabs |
|---|---|---|
| `DPC_ALL_SITES_UPDATE.xlsx` | latest status of every site (best single source) | NEW_SITES (view, plate, magnet, logics, remarks), OLD_SITES (plate, magnet, remarks) |
| `DPC_MASTER_SHEET.xlsx` | team master workbook, 28 tabs; **its tab `MASTER SHEET DDPC PROJECT DETAI` (Plates Status, Magnet Status) is the reference for starting point and magnets at old sites** (blank = not installed). `DPC_ALL_SITES_UPDATE` OLD_SITES had these wrong for some sites | MASTER SHEET DDPC PROJECT DETAI (logic status per site), New_Site_Track, WHEEL_COUNT, CameraInfo, camera_config_details, MODEL_IMPROVEMENT, CURRENT__ISSUE, BAGHA_MEETING, DPC Tasks |
| `MASTER SHEET DPC PROJECT DETAILS.xlsx` | older master (entries up to Dec 2025) | history only |
| `Book 11.xlsx` | Rawan wheel-skidding logic timeline (Aug 2026) | Sheet1 |
| `Book 12.xlsx` | 66-item pre-dispatch and site-acceptance checklist template | Sheet1 |
| `DPC_SOFTWARE_DEPLOYMET_TIMELINE.xlsx` | generic 8-step software deployment timeline | Sheet1 |

## Remote access logins
AnyDesk, NoMachine and web logins are kept **only** in `DPC_MASTER_SHEET.xlsx`, tabs `ANYDESK`,
`NOMACHINE CREDENTIALS` and `WEB CREDENTIALS` (also older copies in `MASTER SHEET DPC PROJECT DETAILS.xlsx`).
This repository is **public**: never copy an ID, password or user name here. Each site file and
`trackers/DPC_SITE_TRACKER.xlsx` (SUMMARY column U) give the tab and Excel row to look up
(AD = ANYDESK, NM = NOMACHINE CREDENTIALS, WEB = WEB CREDENTIALS). Rows move when the sheet is edited:
check the site name in the row before using it.

Client mail lists and engineer phone numbers are in the `MAIL IDS` and `SITE ENGINEERS` tabs: also not copied here.

## The site tracker
`trackers/DPC_SITE_TRACKER.xlsx`: SUMMARY (one row per site, formulas show steps complete and the first
open step), CONFLICTS & GAPS, DISPATCH CHECKLIST (Book 12 template), and one tab per site with a 13-step
timeline (Sr.No, Work Description, Datetime, Status, Remark, Source) modelled on Book 11.
To change it, edit `trackers/build/sites.py` and run `python3 trackers/build/build.py` from the repo root
(needs openpyxl), then update the matching `sites/<site>.md` and `sites/REGISTER.md`.
