# Hirmi
## Summary
STATUS: fresh install with v0.17 on 2026-12-21 (previous install folder removed); all programs running; inspection keeping up after the start-up backlog.

## Hardware
| Item | Value |
|---|---|
| Server | host Dpc-inspection-hirmi, user dpc_inspection_hirmi, Ubuntu 22.04, 938 GB disk, NVIDIA GPU 16 GB |
| Cameras | 2 x Basler (FrameCapture_Basler on both), **3088 x 2064 (6.4 MP)** frames; PySpin (FLIR) not installed and not needed now |
| PLC | [fill in] |
| Wheels per revolution | [fill in: as typed in the installer] |
| Database | hirmi_db (new, empty); old databases hirmi, hirmi_dpc_db, demo left untouched |
| Model | NOV_02_2026_MODEL (20 classes; no magnet/wheel_magnet class -> the skidding check cannot work; no label map needed) |

## History
- 2026-11-13: first install attempts (v0.2/v0.3). 2026-11-30: one-click install v0.8.
- 2026-12-21: fresh install v0.17 without a dpc_defaults.json (DB password asked in a window). The installer kept running after the setup and reopened the wizard (stopped by hand; known installer bug, also at Balaji). Kiosk autostart renamed dpc-kiosk.desktop.off while working.
- 2026-12-21: inference could not keep up at 4 fps with 6.4 MP frames (queues 500+, one out-of-memory restart per side, RIGHT at 11.7 GB GPU); after the restart the queues settled ("now it's working").

## Open
- Switch the kiosk back on before leaving: mv ~/.config/autostart/dpc-kiosk.desktop.off ~/.config/autostart/dpc-kiosk.desktop
- Switch the skidding check off on both sides (model has no magnet class) until a model with magnets/wheel_disc.
- Watch the INF queues; if they grow again: fps 3 (site.yaml capture.cameras[i].fps) or 2x2 binning (development task).
- Mail: sender login not set (no defaults file); recipients = developer for now.
- Fill in PLC and wheel count; record camera serials/IPs.
