# Site register (as of 2026-12-18)
One line per site; details in `sites/<site>.md`. Update the line whenever a site changes.

| Site | Status | Release | Cameras | PLC | Wheels/rev | Mail alarms | Open |
|---|---|---|---|---|---|---|---|
| [Tadipatri (line 4)](tadipatri.md) | running, new software | v0.13 (2026-12-15) | 2 x Basler | Modbus 192.168.1.5 | 190 | OFF since 2026-11-04 | PLC alert 2026-12-15 10:23 to check; mail alarms back on |
| [Balaji](balaji.md) | install paused at model step (2026-12-05); old system running; no starting point | - (target v0.13) | 2 x FLIR | [fill in] | [fill in] | old system | resume install |
| [Hirmi](hirmi.md) | one-click install 2026-11-30 (v0.8); commissioning open | v0.8 | Basler + FLIR | [fill in] | [fill in] | [fill in] | finish commissioning, update |
| [Dhar](dhar.md) | wizard setup 2026-11-15; running old software | - | 2 x FLIR BFS-PGE-23S3C | Siemens S7 (not supported yet) | [fill in] | old system | S7 support, commissioning |
| [Narmada (line [fill in])](narmada.md) | not installed: Ubuntu 20.04 | - | [fill in] | [fill in] | [fill in] | - | upgrade server to Ubuntu 22.04 |
| [Maihar](maihar.md) | production on old software | legacy | 2 x FLIR | Modbus 192.168.2.5 | 190 | old system | migrate to new software |
| [Baga](baga.md) | old software, custom mail variant | legacy | [fill in] | [fill in] | [fill in] | custom | collect details |

## Sites from the OneDrive sheets (added 2026-12-18, not yet checked on site)
Taken from `DPC_ALL_SITES_UPDATE.xlsx` and `DPC_MASTER_SHEET.xlsx`; see `knowledge/06_ONEDRIVE_SOURCES.md`.
Full per-step timeline for every site: `trackers/DPC_SITE_TRACKER.xlsx`.

| Site | Status | Software | Cameras | PLC | Wheels/rev | Open / next |
|---|---|---|---|---|---|---|
| [Narmada F55](narmada-f55.md) | Old system: Old software running; new-software install blocked (server Ubuntu 20.04) | Old system | FLIR BFLY-PGE-31S4C + FLIR BFS-PGE-13Y3C | [fill in] | 129 | Upgrade server to Ubuntu 22.04, then install new software; chase new cable |
| [Narmada F705](narmada-f705.md) | Old system: Old software running; new-software install blocked (server Ubuntu 20.04) | Old system | FLIR BFLY-PGE-31S4C + Basler a2A1920-51gc | [fill in] | 129 | Upgrade server to Ubuntu 22.04, then install new software; magnets; chase new cable |
| [Tadipatri Line 1](tadipatri-line1.md) | Old system: Old system running | Old system | Basler acA2040-35gc + FLIR BFS-PGE-13Y3C | 192.168.2.5 | 291 | Clean left camera; change cable |
| [Tadipatri Line 2](tadipatri-line2.md) | Old system: Old system running | Old system | 2 x FLIR BFS-PGE-31S4C | 192.168.4.2 | 304 | Finish wheel skidding logic; PDF report |
| [Tadipatri Line 3](tadipatri-line3.md) | Old system: Old system running; no plate | Old system | Sheets differ: Basler acA1280-60gc + FLIR BFS-PGE-31S4C (CameraInfo) vs 2 x Basler 24865590 @192.168.4.200, 24492708 @192.168.2.12 (camera_config) | 192.168.4.5 | [fill in] | Plate and magnet installation at next shutdown |
| [Sewagram](sewagram.md) | Old system: Old system running | Old system | FLIR BFLY-PGE-31S4C + FLIR BFS-PGE-31S4C | [fill in] | 149 | No starting point: plate and magnet installation |
| [Rawan](rawan.md) | Old system: Old system running; wheel skidding logic in progress | Old system | 2 x FLIR BFS-PGE-13Y3C | [fill in] | 462 | Finish wheel skidding logic (see Book 11 timeline below); retrain nut-bolt model |
| [Awarpur](awarpur.md) | Old system: Old system running, mostly offline | Old system | 2 x FLIR BFS-PGE-23S3C | [fill in] | 270 | No starting point; fix connectivity, plate and magnets |
| [Pali](pali.md) | Old system: Old system running; plate and magnet pending | Old system | 2 x FLIR BFS-PGE-13Y3C | [fill in] | 216 | Plate and magnet installation at shutdown |
| [Kotputli](kotputli.md) | Old system: Old system running, offline (recharge needed) | Old system | 2 x Basler a2A2600-20gc | [fill in] | 344 | Get the site back online; magnets |
| [Kukurdih Line 1](kukurdih-line1.md) | Old system: Old system running | Old system | 2 x FLIR BFS-PGE-13Y3C | [fill in] | 197 | Magnets |
| [Kukurdih Line 2](kukurdih-line2.md) | Old system: Old system running | Old system | FLIR BFS-PGE-13Y3C + Basler acA1280-60gc | [fill in] | [fill in] | Count wheels; magnets; model data |
| [Bela](bela.md) | Old system: Old system running | Old system | 2 x FLIR BFS-PGE-31S4C (3 fps) | [fill in] | [fill in] | Magnet installation; wheel skidding |
| [Manikgarh](manikgarh.md) | Old system: Installation in progress, site offline | Old system | FLIR BFLY-PGE-31S4C + FLIR BFS-PGE-31S4C | [fill in] | [fill in] | Get site online; finish model |
| [Gujarat (GCW)](gcw-gujarat.md) | New site rollout: Completed 02/11/2026; magnet installed 8/12/2026 | [fill in] | [fill in] | [fill in] | [fill in] | Wheel skidding logic |
| [Rawan 2](rawan-2.md) | New site rollout: view installation complete (2026-12-24) | [fill in] | [fill in] | [fill in] | [fill in] | Plate, magnets, data collection |
| [Dhar 2](dhar-2.md) | New site rollout: Hardware installation in progress | [fill in] | [fill in] | [fill in] | [fill in] | Finish hardware installation |
| [Rajshree](rajshree.md) | New site rollout: View setup complete | [fill in] | [fill in] | [fill in] | [fill in] | Get light register and remove net guard, then data collection |
| [Aditya](aditya.md) | New site rollout: view installation complete (2026-12-24) | [fill in] | [fill in] | [fill in] | [fill in] | Plate, magnets, data collection |
| [Pentnikota Cement 1](pentnikota-1.md) | New site rollout: view, starting point, magnets, 6 mm lens complete (2026-12-24) | [fill in] | [fill in] | [fill in] | [fill in] | PLC integration and data collection |
| [Pentnikota 2](pentnikota-2.md) | New site rollout: view, starting point, magnets, 6 mm lens complete (2026-12-24) | [fill in] | [fill in] | [fill in] | [fill in] | PLC integration and data collection |
| [Nathdwara (line 1)](nathdwara.md) | New site rollout: view installation complete (2026-12-24) | [fill in] | [fill in] | [fill in] | [fill in] | Plate, magnets, data collection |
| [Dala](dala.md) | New site rollout: Working on the view setup | [fill in] | [fill in] | [fill in] | [fill in] | Finish view setup |
| [Vikram 1](vikram-1.md) | New site rollout: Hardware setup location to be decided | [fill in] | [fill in] | [fill in] | [fill in] | Decide hardware location |
| [Vikram 2](vikram-2.md) | New site rollout: Hardware setup location to be decided | [fill in] | [fill in] | [fill in] | [fill in] | Decide hardware location |
| [Vikram 3](vikram-3.md) | New site rollout: Hardware setup location to be decided | [fill in] | [fill in] | [fill in] | [fill in] | Decide hardware location |

## Old sites: starting point and magnets (as of 2026-12-18)
The only two global hardware gaps at old sites. Source: `DPC_MASTER_SHEET.xlsx`, tab `MASTER SHEET DDPC PROJECT DETAI` (Plates Status, Magnet Status).

| Site | Starting point | Magnets | Site-specific hardware issue |
|---|---|---|---|
| Tadipatri Line 1 | YES | YES | Left camera dust; frame drop (3 fps), cable to change |
| Tadipatri Line 2 | YES | YES | - |
| Tadipatri Line 3 | NO | NO | Left camera dust |
| Tadipatri Line 4 | YES | YES | PLC alert 2026-12-15 to check (light/cleaning) |
| Balaji | NO | NO | Object casts a shadow on the camera view (waiting for shutdown) |
| Sewagram | NO | NO | - |
| Narmada F705 | YES | NO | Cable data-transfer issue (3 fps), new cable requested |
| Narmada F55 | YES | YES | Cable data-transfer issue (3 fps), new cable requested |
| Dhar | YES | YES | Siemens S7 PLC (new software needs Modbus) |
| Rawan | YES | YES | - |
| Awarpur | NO | NO | Internet issue, mostly offline |
| Pali | NO (mail sent) | NO (mail sent) | Waiting for shutdown |
| Baga (Bagha) | YES | YES | - |
| Kotputli | YES | NO | Offline, needs recharge |
| Kukurdih Line 1 | YES | NO (pending) | - |
| Kukurdih Line 2 | YES | NO (pending) | View not clear |
| Bela | YES | NO (mail sent) | - |
| Maihar | YES | YES | - |
| Manikgarh | YES | NO (mail sent) | Site offline |
