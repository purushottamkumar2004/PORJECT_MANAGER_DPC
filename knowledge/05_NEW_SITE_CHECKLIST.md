# 05. New site checklist

## A. Before the visit (collect from the client / sales)
- [ ] Site name, plant, DPC line number, client contacts (roles: mechanical, electrical/PLC, IT, plant head)
- [ ] Wheels per revolution of this DPC; chain speed [fill in unit]
- [ ] Starting-point **plate** installed? (photo) If not: send the plate mail (templates/mails/plate_not_installed.md)
- [ ] Camera, light, cleaning mounting ready at our positions (photos)
- [ ] PLC: Modbus TCP or S7; IP; light / cleaning / conveyor-status registers (standard 4109 / 4106 / 4098 at 192.168.1.5)
- [ ] Network: cable to server, internet for updates and mail (yes/no)
- [ ] Mail recipient list (who gets defect mails)
- [ ] Power + UPS; compressed air for cleaning (if air nozzle)
- [ ] Server prepared to the standard (Ubuntu 22.04, NVIDIA/CUDA, detectron2 in ~/Documents/detectron2, camera SDK, MySQL, Firefox)
- [ ] Model trained for this site (`model_final.pth` + classes `.json`) or plan to collect images first

## B. Installation day
- [ ] USB kit in `~/Documents/dpc_install/`, `make_kit.sh` says "The kit is complete."
- [ ] Double-click Install DPC (on the Desktop, not inside Files; right-click > Allow Launching if asked)
- [ ] Setup: Cameras (stop old programs first) -> Model (conveyor running, light on) -> Sides -> PLC -> Mail -> Apply
- [ ] Record serials, IPs, which camera is LEFT/RIGHT, exposure in the site file

## C. Acceptance (sign-off with the client)
- [ ] Both cameras live at ~4 fps, images sharp, light on, cleaning pulse works
- [ ] PLC connected, conveyor status read
- [ ] Plate seen on both sides; one full revolution counted = wheels per revolution on both sides
- [ ] Auto-ROI learned (both sides)
- [ ] Test mail received by the client list (or mail intentionally off)
- [ ] A few real or simulated defects checked with the client
- [ ] Client UI (port 8090, on by default for new installs since 2027-01-01): opens on the kiosk; agree with the client which plant PCs may open it (the Light/Clean buttons work only on the server itself until login exists); if only some PCs, close 8090 for the rest in the firewall
- [ ] Site file `sites/<site>.md` complete; REGISTER line updated (the site chat keeps it; it is the master for this site)

## D. Site data sheet (copy into the site file)
| Value | Value at this site |
|---|---|
| Server model, login user, hostname | |
| Release | |
| CAM1 = LEFT: make, serial, IP, resolution, exposure | |
| CAM2 = RIGHT: make, serial, IP, resolution, exposure | |
| PLC: type, IP, registers | |
| Wheels per revolution | |
| Model package and version per side | |
| DB name | |
| Mail: on/off, recipients kept in the site settings (not here) | |
| Client UI: port, which PCs may open it | |
