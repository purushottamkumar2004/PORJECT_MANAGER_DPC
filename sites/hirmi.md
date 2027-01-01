# Hirmi
## Summary
STATUS (2027-01-01): running on code ffa569f (tag v0.25); model dpc_maskrcnn_hirmi 2026.12.31 switched on 2027-01-01 15:21, result check pending; cycle reset by wheel count (216); client UI on port 8090. Next step: check the 2026.12.31 model (counting uniformity both sides, restarts stay 6), then PLC, mail and commissioning.

## Hardware
| Item | Value |
|---|---|
| Server | host Dpc-inspection-hirmi, user dpc_inspection_hirmi, Ubuntu 22.04.5, Python 3.10.12, NVIDIA RTX 2000 Ada (16 GB), 938 GB disk; prepared machine |
| Cameras | 2 x Basler (FrameCapture_Basler on both), 3088 x 2064 (6.4 MP) frames, about 2.95 fps measured per side (2026-12-29); serials, IPs, exposure: not recorded. (The 2026-11 opener said one Basler + one FLIR; the 2026-12-21 install runs 2 x Basler.) |
| Camera sides | CAM1 = LEFT, motion rtl; CAM2 = RIGHT, motion ltr |
| PLC | assumed the standard Modbus panel 192.168.1.5, registers 4109 (light) / 4106 (cleaning) / 4098 (conveyor status): not verified |
| Network | not recorded |
| Kiosk | autostart dpc-kiosk.desktop; with client_ui enabled the kiosk opens the client UI (8090) at login; whether autostart was switched back on after 2026-12-21: not recorded |
| Database | hirmi_db; old databases hirmi, hirmi_dpc_db, demo left untouched |

## Machine
| Item | Value |
|---|---|
| Wheels per revolution | **216** (measured 2026-12-29: RIGHT counted 216 in each of three revolutions between LEFT plate passages); physical count still to be confirmed by the client |
| total_wheel_count / expected_cycle_total | 216 / 216 (was 217 until 2026-12-29 23:09) |
| Cycle reset | cycle.reset_by **wheel_count** (RIGHT never sees the plate; the 2026.12.31 model has no plate class at all) |
| Revolution time | 745-748 s; one wheel about every 3.4 s (10 frames) |
| Geometry | about one wheel spans the frame width |
| Tracker | new_wheel_jump_px 100 both sides (not the cause of the LEFT double count: counted jumps are 1200-2900 px) |

## Model (same model name on both sides)
| Date switched | Version | Classes | Label map | Notes |
|---|---|---|---|---|
| 2026-12-21 | dpc_maskrcnn_hirmi 2026.12.21 | 20 (incl. plate, dusty clip classes, top chain classes; no wheel_magnet) | {} | from NOV_02_2026_MODEL (assumed); LEFT false half_wheel at the left edge -> double count |
| 2026-12-30 16:50 | 2026.12.13 = Mahir_Bella_Tadipatri_Combined_Model | 13 (wheel, half_wheel, plate, bucket_clip, half_bucket_clip, nut_bolt, wheel_bolt, wheel_stand, wheel_magnet, bottom_chain classes) | {} | multi-site model, not trained on Hirmi; no dusty or top chain classes; result check never reported |
| **2027-01-01 15:21** | **2026.12.31 = HIRMI_DEC_31_MODEL** | 11: half_wheel, bottom_chain_bolt, bottom_chain, bottom_chain_bolt_clip, half_bottom_chain, bucket_clip, nut_bolt, wheel_bolt, wheel, half_bucket_clip, wheel_disc | {} | **no plate class** (site must stay on wheel_count); no dusty clip classes (false "bolt missing" risk on dusty clips, half-clip check never runs); no wheel_magnet (skidding stays off). Self-test passed; 0 errors in the first minute |
Installed versions: 2026.12.13, 2026.12.21, 2026.12.31 (current 2026.12.31, previous 2026.12.13). Back to the old Hirmi model: `supervisor.py model switch dpc_maskrcnn_hirmi 2026.12.21 --confirm`.

## Settings that differ from defaults
- cycle.reset_by: wheel_count; total_wheel_count 216
- client_ui: enabled, port 8090 (engineering UI stays on 8080)
- skidding: off (no wheel_magnet class)
- bolt check method, auto-ROI state, object sizes: not recorded (Learn now not done since the 2026-12-21 install)
- mail: sender login and recipients not recorded (recipients = developer as of 2026-12-21); mail switches (F185) not recorded

## History
- 2026-11-13: first install attempts (v0.2/v0.3).
- 2026-11-30: one-click install v0.8 started (old ~/INSIGHTZZ deleted, model packaged); stopped at the boot-service step waiting for the sudo password in the terminal.
- 2026-12-21: fresh install v0.17 without a dpc_defaults.json (DB password asked in a window). The installer kept running after the setup and reopened the wizard (stopped by hand; known installer bug, also at Balaji). Kiosk autostart renamed dpc-kiosk.desktop.off while working.
- 2026-12-21: inference could not keep up at 4 fps with 6.4 MP frames (queues 500+, one out-of-memory restart per side, RIGHT at 11.7 GB GPU); after the restart the queues settled.
- 2026-12-29: code updated v0.17 -> main ffa569f (later tagged v0.25; v0.24 + mail switches F185); Supervisor restarted.
- 2026-12-29 15:05: client UI switched on: site.yaml client_ui {enabled: true, port: 8090}; workers.yaml client_ui added by hand (backup config/backup/workers.yaml.20261229-150544-656413); Supervisor reload, inspection not restarted; port 8090 listening.
- 2026-12-29 22:55: measured: both sides about 2.95 fps, INF backlog 3-7 (inference keeps up). LEFT counts about +50 % (double count), RIGHT counts one wheel every 3.33-3.46 s, 100 % uniform.
- 2026-12-29 23:09: total_wheel_count and expected_cycle_total 217 -> 216 (backup config/backup/site.yaml.20261229-230916-751349); reload --confirm restarted inspection_left, inspection_right, ui, client_ui.
- 2026-12-29 23:10: cycle traces recorded on LEFT and RIGHT (hirmi_LEFT_trace_2026-12-29_125938.zip, hirmi_RIGHT_trace_2026-12-29_130324.zip); handoff to DPC MASTER; analysis found a false half_wheel at the LEFT edge from the model -> fix by a new model only (no counter code change).
- 2026-12-30 16:50: model switched to 2026.12.13 (combined Maihar/Bella/Tadipatri model); both inspections restarted.
- 2027-01-01 15:21: model switched to 2026.12.31 (HIRMI_DEC_31_MODEL, 11 classes, no plate); self-test passed; both inspections restarted; 15:22 both RUNNING, 0 errors, RESTARTS 6.
- 2027-01-01: this chat (SITE-hirmi) is the master for the Hirmi documentation.

## Open
- **Check model 2026.12.31** (from 15:40 on 2027-01-01): counting uniformity on both sides (median gap about 3.4 s, about 100 % within +-25 %, no short gaps), RESTARTS stay 6, no errors. If RIGHT gets worse: back to 2026.12.21. Who: developer with SITE-hirmi.
- Watch bolt alarms with the 2026.12.31 model (no dusty clip classes). Who: developer, next days.
- Note to DPC MASTER: the 2026.12.31 model has no plate class, so Hirmi must stay on cycle.reset_by wheel_count (with plate it would skip every frame); the model switch self-test prints no summary.
- Confirm the physical wheel count 216 with the client.
- Old PLC script: check `pgrep -af cleaning_mechanism` (untracked workers/plc/cleaning_mechanism.log in code/); stop it if it runs beside the plc worker (F190).
- Verify the PLC (IP, registers, light) and record it.
- Mail: set the sender login and recipients; record the mail switches.
- Record camera serials, IPs, exposure.
- Kiosk: confirm the autostart is on (the kiosk now opens the client UI on 8090).
- Learn now on LEFT and RIGHT, then commissioning sign-off.
