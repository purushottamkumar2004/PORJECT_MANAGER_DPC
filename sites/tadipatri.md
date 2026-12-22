# Tadipatri (line 4)
## Summary
STATUS: running on the new software, release **v0.13** (2026-12-15). Mail alarms OFF since 2026-11-04 (defects still recorded and visible in the UI). Disk mail on.

## Hardware
| Item | Value |
|---|---|
| Server | HP Z2 Tower G9, host dpc-tadipatri, user dpc_tadipatri, 938 GB NVMe (one disk) |
| CAM1 = LEFT | Basler, serial 24874775, IP 192.168.1.102, 1280x1024, 4 fps (serials swapped on site 2026-10-28, corrected 2026-11-04) |
| CAM2 = RIGHT | Basler, serial 24824427, IP 192.168.1.103, 4 fps |
| Exposure | per camera in the site settings (1500 / 2000 us originally) |
| PLC | Modbus TCP 192.168.1.5:502; light 4109 (1 = on), cleaning 4106 (pulse 10 s), conveyor status 4098 |
| Wheels per revolution | 190 |
| Database | tadipatri4 |
| Old system | old desktop UI still on the machine; old programs in ~/INSIGHTZZ/old |

## Software
- Models: LEFT dpc_maskrcnn_left **2026.12.18** (switched 2026-12-19; 13 classes = the 12 before + wheel_disc, which no check uses; previous 2026.12.09), RIGHT dpc_maskrcnn_right 2026.10.29.
- All four checks on. Auto-ROI learned 2026-11-06. Images kept about 20 h.

## History
- 2026-10: first install of the new software; serial swap corrected 2026-11-04.
- 2026-11-04: per-side models; mail alarms switched off (false alarms).
- 2026-12-05: v0.10. 2026-12-08: v0.11 (wheel frames tool working). 2026-12-11: LEFT model 2026.12.09.
- 2026-12-14: v0.12 (inspection thresholds page). 2026-12-14: false nut-bolt missing on clips at the image edges (about 28,000 edge checks/day).
- 2026-12-15: v0.13, edge clips no longer judged: 0 edge clips checked after the restart; accepted.
- 2026-12-21: v0.16; LEFT bolt check Method = Per clip (finds the three real clips 57/148/173 every revolution). Developer decision: share of short frames raised to 40 % on LEFT (one record per clip per 24 h is enough; borderline clips at ~33 % such as 117/125 drop out; the real clip at 173 is still caught in most revolutions). First revolution after a restart labels wheels +1/+2 until F162 is live.
- 2026-12-20: REAL missing nut-bolts confirmed from images on LEFT wheels 148, 57, 173 (re-confirmed by the system almost every revolution: 736 / 564 / 454 times on 2026-12-20). Also frequent: 58, 149, 100 (to check on site). Sporadic wheels (1-13 repeats/day) are likely false alarms. Client not yet informed (alarm mails are off).
- 2026-12-22: v0.19 (angle skidding rule F160 + Method field in Settings). LEFT skidding set to angle_shadow (one-day comparison, then angle); RIGHT stays y_travel.
- 2026-12-19: LEFT model 2026.12.18 (new class wheel_disc) switched, working.
- 2026-12-15 10:23: alert "The PLC does not answer" (light/cleaning) - to check.

## Open
- Inform the client of the missing bolts on LEFT wheels 148, 57, 173 and ask for a check of 58, 149, 100 (our numbers may be 1-2 ahead of the physical count from the plate).
- Wheel count: the system counts 198 per revolution, stable (387 of 395 revolutions LEFT, 391 of 395 RIGHT over 3 days); configured 190. Confirm the physical count with the client (197 or 198: the first counted wheel is the one still in view at the plate), then set it.
- Check the PLC alert of 2026-12-15; confirm light and cleaning work.
- Decide when to switch alarm mails back on (client list kept in the site settings).
- Remove the old desktop UI when the client is used to the new UI.
