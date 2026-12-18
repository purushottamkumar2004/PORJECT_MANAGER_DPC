# 04. Troubleshooting: symptom -> cause -> first check
Read-only checks first. Restarting inspection loses the wheel count until the next plate.

| Symptom | Usual causes | First check |
|---|---|---|
| No inspection, wheel number blank/0 for long | plate not installed / not detected; cameras stopped; inspection restarting | live image: is the plate on the chain and visible? `supervisor.py status` |
| Both cameras stop together | shared Ethernet port, switch, power | link LEDs, cable, switch power |
| One camera stops / "not delivering images" | cable, camera power/PoE, IP changed, another program holds the camera | ping the camera IP; status page; old programs still running? |
| "PLC does not answer" | PLC off, cable, IP changed, PLC program changed | ping 192.168.1.5 (or the site's IP); ask client's PLC team |
| Light not on at night | PLC not answering, register changed, lamp failed | PLC alert; look at the lamp |
| Images dusty/blurred | cleaning not working, no air, camera glass dirty | last cleaning time; ask for manual cleaning |
| Many false nut-bolt missing | dust/light/reflection, camera moved, model weak, edge clips (fixed v0.13) | open defect images: where in the image, what does the clip look like |
| False wheel missing | detection misses wheels, belt stops shorter than 20 frames | how long the gaps were; was the belt stopped? |
| False skidding | magnet not detected, very slow belt | magnet visible in images? log "CY History ... Range" values |
| Cycle restart defects / wrong wheel numbers | plate missed or seen twice, plate damaged/covered | plate images; plate condition on site |
| "detections outside their learned area" | camera moved, view changed | compare live image with an old one; relearn auto-ROI if the change is intended |
| Disk mails (75/85/90 %) | images not deleted fast enough, other big folders | UI disk page; `df -h` |
| No alert mails | mail disabled for the site, internet, mail login expired | site file: mail on/off; System > Alerts |
| UI not opening | ui program stopped, Firefox kiosk closed | `supervisor.py status`; open http://localhost:<port> |
| After update something odd | new release behaviour | `git describe --tags`; roll back to the previous tag if needed |

## Useful commands (on the server)
```
cd ~/INSIGHTZZ/code && git describe --tags && python3 supervisor/supervisor.py status
python3 scripts/dpc_check.py                       # quick health check of the whole site
tail -30 ~/INSIGHTZZ/logs/inspection_left.log     # detailed inspection log (right: inspection_right.log)
python3 supervisor/supervisor.py model status      # which model each side runs
df -h ~                                            # disk
```
