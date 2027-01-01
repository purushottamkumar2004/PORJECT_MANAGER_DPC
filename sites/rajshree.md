# Rajshree
## Summary
STATUS: new site, installation starting (2026-12-31). Target release: v0.24 (latest tag on GitHub 2026-12-31; v0.25 is not tagged yet).

## Hardware
| Item | Value |
|---|---|
| Server | HP Z2 Tower G9, host conveyor-HP-Z2-Tower-G9-Workstation-Desktop-PC, user conveyor_inspection_rajshree; NVIDIA RTX 2000 Ada 16 GB (driver 580.173.02); 16 GB RAM; 938 GB NVMe, 599 GB free; Ubuntu 22.04.5, Python 3.10.12; eno1 192.168.1.121/24 (camera/PLC network range); second network enxac0033aa9633 192.168.8.100/24 (USB, probably internet) |
| Cameras | 2 x Basler a2A2600-20gcBAS: serial 40746977 at 192.168.1.102, serial 41918128 at 192.168.1.201; [fill in: which is LEFT / RIGHT, resolution, exposure] |
| PLC | 192.168.1.5, port 502 (Modbus TCP) open, answers ping; registers [to confirm in the setup: standard light 4109, cleaning 4106, conveyor status 4098] |
| Wheels per revolution | [fill in: counted on site] |
| Motion | [fill in: LEFT and RIGHT direction (rtl / ltr)] |
| Plate | [fill in: on the chain yes/no]. The model has no plate class, so cycle.reset_by must be wheel_count either way |
| Database | rajshree_db (new, created 2026-12-31) |
| Model | DEC_30_RAJSHREE_MODEL (12 classes: bottom_chain_bolt, wheel, bottom_chain_bolt_clip, half_wheel, bottom_chain, wheel_bolt, wheel_disc, wheel_magnet, nut_bolt, bucket_clip, half_bottom_chain, half_bucket_clip); wheel_magnet yes, wheel_disc yes, plate no, dusty classes no; names match the software, no label map needed |
| Mail | [fill in: sender type (Graph/SMTP), recipients; instant alarms on/off, daily report] |

## History
- 2026-12-31: installation planned. This file was first created as a copy of aditya.md; Aditya's server, model, pre-check results and blocker were removed (not facts of this site).

- 2026-12-31: pre-checks OK: GPU, disk, torch 2.5.1+cu121 with CUDA, detectron2 0.6 (pip package in ~/.local; folder ~/Documents/detectron2 also there), pypylon, MySQL, Firefox, git; both cameras found; model zip intact. No PySpin (not needed: both cameras are Basler). mosquitto missing (the installer adds it). No old INSIGHTZZ folder, no install kit and no defaults file yet.
- 2026-12-31: model kit built: Documents/dpc_install/dpc_model.zip (model_final.pth + classes.json, 12 classes).
- 2026-12-31: standard R101 FPN config OK, from the installed detectron2 package (~/.local); ~/Documents/detectron2 holds only the offline install files. The installer will warn "not in the standard place": harmless.
- 2026-12-31: read-only GitHub token stored on the server; the code repository is readable (newest tag there: v0.24).
- 2026-12-31: install kit v0.24 ready in Documents/dpc_install with the icon on the Desktop; no company defaults file (the installer asks for the DB password). Plan: recipients left empty at the install, so no mails go out until the mail is set up.
- 2026-12-31: PLC reachable at the standard address, Modbus port open.
- 2026-12-31: installer v0.24 stopped at the database step with an empty reason. Cause: the Python library pymysql was damaged on this server (its __init__.py was there but without the connect function; how it got damaged is not known); the MySQL password was not the problem. Reinstalled only pymysql (1.2.4): works; the 8 other libraries checked are OK.
- 2026-12-31: database rajshree_db created and seeded by hand with the installer's own script (MySQL 8.0.46).
- 2026-12-31: installer v0.24 stopped at the model step, again with an empty reason. Cause (reproduced from the code): a Python warning is mixed into the packager's answer, so the installer cannot read it. The model kit is fine. Next run of the installer with Python warnings switched off (PYTHONWARNINGS=ignore, for that run only; no code change).

## Open
- Note for MASTER (INSTALLER), blocks a fresh install: install.sh step 6d reads make_model_package.py with 2>&1. With the detectron2 of this server, importing model_zoo prints "UserWarning: pkg_resources is deprecated as an API" on stderr, so the answer is no longer pure JSON: json_field gives "" for ok and error, the window says "The model could not be packaged" without a reason, although the packaging can have worked; each Check again makes another version folder. Same pattern in step 6b and 6c. Expected: read stdout only, keep stderr for the log and for the message. Every server with a new setuptools and the pip detectron2 will hit it. Rajshree 2026-12-31, v0.24.
- Note for MASTER (INSTALLER): the library check in install.sh is only "import X", so a damaged pymysql (import works, no connect) passes as FOUND. db/bootstrap.py then ends with a Python error (module 'pymysql' has no attribute 'connect'), and the window shows no reason and asks for the MySQL password, which misleads. Expected: check that pymysql.connect exists (same idea for the other libraries) and show the last error line when the output is not JSON. Seen once, Rajshree 2026-12-31, v0.24.
- Right after Apply: set Cycle reset to Total wheel count (engineering UI, Settings > Site); with the default (plate) inspection would wait for ever, the model cannot see a plate.
- RAM is 16 GB and 9.2 GB was in use before the install, swap full: the Files app (nautilus) alone held 3.7 GB; closed, 9.5 GB available now. Watch the memory in the first hour.
- Skidding: shadow day with the angle method, then angle (model has wheel_disc and wheel_magnet).
- Collect the remaining facts above: PLC, wheels per revolution, motion, plate, mail.
- 2026-12-31: cycle reset_by wheel_count, total_wheel_count 231 (~20 wheels/min). Auto-ROI armed both sides (no roi.json yet).
- 2026-12-31 18:22: client UI switched on (port 8090, was never enabled at install); workers.yaml regenerated (mail kept on); Supervisor restarted, 9 programs RUNNING. F193 opened: new installs get the client UI on by default.
- 2027-01-01: disk 98 % full, 20 h after the start. Raw images take 557 GiB (oldest 21.0 h, about 26.5 GiB per hour, both cameras together), but cleanup.raw_image_hours is 24 (default), so nothing was old enough to delete. At 95 % the cleanup emptied INF every 12 s: inspection missed images and the wheel count and defects of that time are not reliable. Supervisor stopped by the developer 11:17. Fix proposed: raw_image_hours 12, and remove raw images older than 12 h once by hand before the restart.
- 2027-01-01, to check: ~/.local/share holds 234 GB (not DPC data; perhaps the desktop trash).
- Note for MASTER (CONFIG, W-cleanup): (1) the default raw_image_hours 24 does not fit two 5 MP cameras on a 938 GB disk (about 1.4 MB per image, 2.8 images/s per camera): the disk is full before the first image is old enough. Expected: above raw_delete the oldest raw images go even when younger, or the installer works out the hours; Settings > Cleanup in the engineering UI (port 8080) has no field for the hours. (2) cleanup.log stops at 10:51:57 right after "Disk usage crossed threshold: 95.03%" (the step that sends the disk mail), no further pass until the stop about 11:17, although the cameras kept writing. Cause not known. Rajshree 2027-01-01.
- 2027-01-01 12:05: cleanup.raw_image_hours = 12 set in site.yaml and rendered (Supervisor restarted 11:49, wheel count started again). The cleanup hung again, so 208,745 raw images older than 12 h were deleted once by hand: disk 99 % -> 69 %, 284 GB free. Only the cleanup restarted. To check: new cleanup.log lines after 12:05, and that it deletes by itself when the disk passes 85 % (expected about 17:30).
- Note for MASTER (W-cleanup, common/heartbeat), more facts on the hang above: it happened at 2 of 2 starts with the disk above 90 % (10:51:57 and 11:49:50), each time right after the line "Disk usage crossed threshold" and within 5 ms of the heartbeat start. Process state after 15 min: futex_wait_queue (waiting on a lock), no network connection, no error in any log; at 11:13 it did not stop on SIGTERM within 15 s and got SIGKILL. The next step in the code is the first `import requests` for the disk mail while the heartbeat thread imports paho: a clash there is possible but NOT proven (not reproduced in 3 tries on another machine). The Supervisor kept showing RUNNING. Expected: delete first, mail afterwards (a mail problem must never stop the deletion); import requests at program start; restart a cleanup whose pass does not finish. Effect today: disk 99 % full.
