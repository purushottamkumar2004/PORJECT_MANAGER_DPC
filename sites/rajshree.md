# Rajshree
Documentation owner: chat SITE-rajshree (site master, rule of 2027-01-01). Other chats send their lines there.

## Summary
STATUS (2027-01-01): installed on 2026-12-31 and running, release **v0.24**; commissioning not finished. Cameras, counting by wheel count, cleanup (12 h raw images), engineering UI (port 8080) and client UI (port 8090) work. The RIGHT bolt check gives false alarms, most likely because the model misses bolts on RIGHT. Next step: compare RIGHT and LEFT pictures, then label RIGHT images and retrain.

## Hardware
| Item | Value |
|---|---|
| Server | HP Z2 Tower G9, host conveyor-HP-Z2-Tower-G9-Workstation-Desktop-PC, user conveyor_inspection_rajshree; Ubuntu 22.04.5, Python 3.10.12; 16 GB RAM, 2 GB swap |
| GPU | NVIDIA RTX 2000 Ada, 16 GB, driver 580.173.02; torch 2.5.1+cu121, detectron2 0.6 (pip package in ~/.local) |
| Disk | 938 GB NVMe, one disk; 69 % used on 2027-01-01 12:07. Of this 234 GB is the desktop Trash (not DPC data) |
| Cameras | 2 x Basler a2A2600-20gcBAS, 2600 x 2128: serial 40746977 at 192.168.1.102, serial 41918128 at 192.168.1.201. CAM1 = LEFT, CAM2 = RIGHT; [fill in: which serial is CAM1 / CAM2, exposure, configured fps]. Measured about 2.8 images/s per camera, about 1.4 MB per image, 26.5 GiB per hour for both |
| PLC | 192.168.1.5, Modbus TCP port 502 (port 102 closed); registers [fill in: not confirmed on site; standard is light 4109, cleaning 4106, conveyor status 4098] |
| Network | eno1 192.168.1.121/24 (cameras and PLC); USB adapter enxac0033aa9633 192.168.8.100/24 (probably internet); plant network for the client's PCs: not connected as far as known |
| Kiosk | installed by the installer; [fill in: autostart checked yes/no]. Closed by hand on 2026-12-31 while working |
| Database | rajshree_db (new, created 2026-12-31), MySQL 8.0.46 |

## Machine
| Item | Value |
|---|---|
| Wheels per revolution | 231 set; [fill in: measured on the chain or from a drawing]; about 20 wheels per minute, so about 11.5 minutes per revolution |
| Cycle | total_wheel_count 231, cycle.reset_by wheel_count: wheel numbers start at 1 at every start of inspection and are not fixed to a physical wheel |
| Plate | [fill in: on the chain yes/no]; the model has no plate class, so it cannot be used now |
| Motion | RIGHT ltr; LEFT [fill in] |

## Model
| Item | Value |
|---|---|
| Both sides | DEC_30_RAJSHREE_MODEL, installed as dpc_maskrcnn_rajshree, in use since 2026-12-31; version [fill in]; score limit 0.5 |
| Classes (12) | bottom_chain_bolt, wheel, bottom_chain_bolt_clip, half_wheel, bottom_chain, wheel_bolt, wheel_disc, wheel_magnet, nut_bolt, bucket_clip, half_bottom_chain, half_bucket_clip |
| Missing | plate; dusty clip classes (dusty clips may give false "bolt missing"). No label map needed |

## Settings that differ from the defaults
| Setting | Value |
|---|---|
| Bolt check method | LEFT and RIGHT clip_shadow (the per-frame rule still decides); min_short_ratio LEFT 0.5, RIGHT 0.8; revolutions needed: default (1) as far as seen |
| Skidding method | LEFT and RIGHT angle_shadow |
| Auto-ROI | mode filter; learned on both sides 2026-12-31 18:45, all 12 classes |
| Cleanup | raw_image_hours 12 (default 24) since 2027-01-01; limits 75 / 85 / 90 / 95 % |
| Mail | sender login and addresses are set (seen in the cleanup log); recipients [fill in: developer only, or the client too]; instant alarms were ON on 2027-01-01 (rows marked as sent); daily report [fill in] |
| Client UI | on, port 8090 |

## History
- 2026-12-31: installation planned. This file was first a copy of aditya.md; Aditya's facts were removed.
- 2026-12-31 10:41: pre-checks OK: GPU, disk, CUDA, detectron2, pypylon, MySQL, Firefox, git; both cameras found; model zip intact. PySpin not installed (not needed). mosquitto was missing (the installer adds it).
- 2026-12-31: model kit built (model_final.pth + classes.json); standard R101 FPN config found in the detectron2 package. Files app closed (it held 3.7 GB RAM).
- 2026-12-31: read-only GitHub token stored on the server. Install kit v0.24 ready; no company defaults file.
- 2026-12-31 11:13: PLC answers at the standard address, Modbus port open.
- 2026-12-31 13:31: installer stopped at the database step: the Python library pymysql was damaged (how is not known). Only pymysql reinstalled (1.2.4); rajshree_db created.
- 2026-12-31 14:04: installer stopped at the model step: a Python warning was mixed into the packager's answer. Installer run again with PYTHONWARNINGS=ignore (that run only). The setup wizard then had no model; dpc_model.zip was chosen in Advanced.
- 2026-12-31, about 14:20: installation finished, v0.24, cameras writing images.
- 2026-12-31: cycle.reset_by wheel_count, total_wheel_count 231.
- 2026-12-31 18:22: client UI (port 8090) switched on, workers.yaml regenerated, Supervisor restarted, 9 programs RUNNING.
- 2026-12-31 18:45: auto-ROI learned on both sides.
- 2027-01-01 11:13: everything stopped by the developer, disk 98 % full. Raw images took 557 GiB, the oldest was 21 h old, but the limit was 24 h, so nothing was deleted. From 95 % on the cleanup emptied INF every 12 s: wheel count and defects of that time are not reliable. MySQL was restarted by the developer.
- 2027-01-01 11:49: raw_image_hours 12 set, Supervisor restarted (wheel count from 1). The cleanup hung at its start (disk above 90 %).
- 2027-01-01 12:05: 208,745 raw images older than 12 h deleted once by hand, disk 99 % -> 69 %; only the cleanup restarted, runs normally since (checked 12:07).
- 2027-01-01, before 12:08: both cameras stopped by the developer on purpose, later started again (time not recorded).
- 2027-01-01 14:54, 15:12, 15:37, 15:39, 15:57: RIGHT inspection started again (reasons not recorded); each start begins at wheel 1.
- 2027-01-01 15:56: RIGHT bolt check: 190 "bolt missing" rows on 190 different wheels, all after 15:00; LEFT 0. The newest 25 rows were marked as mailed. The clip rule would alarm too (2,003 log lines), so method clip does not help. Auto-ROI is not the cause (RIGHT nut_bolt: 8,606 inside, 0 outside). In all 8 logged clip passages (wheels 88-96) the same clip shows 2 bolts in at least one frame and 0 or 1 in most others. Bolts found / expected from the clips seen: RIGHT 0.62, LEFT 0.72 (0.58 and 0.70 on 2026-12-31; clips at the image edge are included).
- 2027-01-01 16:21: this chat became the site master; file brought up to date.
- 2027-01-01, before 16:26: mail program stopped by the developer (as told; no output seen). It starts again at the next service restart unless the alarms are switched off in the settings.

## Open
| What | Who | When |
|---|---|---|
| Switch instant alarms off in the settings before the mail program is started again | Developer | now |
| Say who received the false alarm mails (developer only, or the client too); if the client did, send a short explanation | Developer, then SITE-rajshree | now |
| RIGHT bolt check: switch off until the model is better (proposed 2027-01-01, not confirmed) | Developer | now |
| Save RIGHT images for training (raw images are kept only 12 h); send right_defect, right_raw and left_raw pictures for the quality check (light, focus, exposure) | Developer | now |
| Label RIGHT images and retrain (nut_bolt on RIGHT); add a plate class if a plate is on the chain | Developer / model training | [fill in] |
| Cleanup: see that it deletes by itself when the disk passes 85 % | Developer | about 5-6 h after the cameras were started |
| Until the cleanup bug is fixed: no restart of the service while the disk is above 90 % | Developer | until a new release |
| Empty the desktop Trash (234 GB) after looking at what is in it | Developer | [fill in] |
| Count check on both sides over full revolutions; confirm 231 on the chain | Developer, SITE-rajshree | before commissioning |
| Skidding: read the shadow results of both sides, then method angle | SITE-rajshree | after one shadow day |
| PLC: confirm that the light and the cleaning really switch | Developer | before commissioning |
| Memory: 16 GB RAM, watch it with all programs running | Developer | before commissioning |
| Fill in: camera serial per side, exposure, fps, LEFT motion, model version, mail recipients, kiosk autostart | Developer | before leaving the site |

## Notes for MASTER (code; sent as text, not fixed here)
- (INSTALLER), blocks a fresh install: install.sh step 6d reads make_model_package.py with 2>&1. With the detectron2 of this server, importing model_zoo prints "UserWarning: pkg_resources is deprecated as an API" on stderr, so the answer is no longer pure JSON: json_field gives "" for ok and error, the window says "The model could not be packaged" without a reason, although the packaging can have worked; each Check again makes another version folder. Same pattern in step 6b and 6c. Expected: read stdout only, keep stderr for the log and for the message. Every server with a new setuptools and the pip detectron2 will hit it. Rajshree 2026-12-31, v0.24.
- (INSTALLER): the library check in install.sh is only "import X", so a damaged pymysql (import works, no connect) passes as FOUND. db/bootstrap.py then ends with a Python error (module 'pymysql' has no attribute 'connect'), and the window shows no reason and asks for the MySQL password, which misleads. Expected: check that pymysql.connect exists (same idea for the other libraries) and show the last error line when the output is not JSON. Seen once, Rajshree 2026-12-31, v0.24.
- (CONFIG, W-cleanup): (1) the default raw_image_hours 24 does not fit two 5 MP cameras on a 938 GB disk (about 1.4 MB per image, 2.8 images/s per camera): the disk is full before the first image is old enough. Expected: above raw_delete the oldest raw images go even when younger, or the installer works out the hours; Settings > Cleanup in the engineering UI (port 8080) has no field for the hours. (2) cleanup.log stops at 10:51:57 right after "Disk usage crossed threshold: 95.03%" (the step that sends the disk mail), no further pass until the stop at 11:13, although the cameras kept writing. Cause not known. Rajshree 2027-01-01.
- (W-cleanup, common/heartbeat), more facts on the hang above: it happened at 2 of 2 starts with the disk above 90 % (10:51:57 and 11:49:50), each time right after the line "Disk usage crossed threshold" and within 5 ms of the heartbeat start. Process state after 15 min: futex_wait_queue (waiting on a lock), no network connection, no error in any log; at 11:13 it did not stop on SIGTERM within 15 s and got SIGKILL. The next step in the code is the first `import requests` for the disk mail while the heartbeat thread imports paho: a clash there is possible but NOT proven (not reproduced in 3 tries on another machine). The Supervisor kept showing RUNNING. Expected: delete first, mail afterwards (a mail problem must never stop the deletion); import requests at program start; restart a cleanup whose pass does not finish. Effect today: disk 99 % full.
