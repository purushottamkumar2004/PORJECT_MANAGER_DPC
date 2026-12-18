# 03. Software and UI (for site work)
Last updated 2026-12-18, release v0.13. Code repository: purushottamkumar2004/DPC (separate Project).

## 1. Programs on the server (all started and watched by the Supervisor)
| Program | Does |
|---|---|
| frame_capture_cam1 / cam2 | grabs images from each camera |
| inspection_left / right | AI detection, wheel counting, checks, defects |
| plc | light ON, cleaning pulses, conveyor status |
| cleanup | deletes old images by age and disk use, disk mails |
| mail | alert mails for new defects (can be disabled per site) |
| ui | the web UI (browser on the server screen, kiosk) |
Service name: `dpc-supervisor`. Status: `cd ~/INSIGHTZZ/code && python3 supervisor/supervisor.py status`.
Folders: `~/INSIGHTZZ/code` (software), `config` (site settings, secrets, never shared),
`logs` (detailed logs `logs/inspection_left.log` etc.), `data` (images, models).

## 2. UI pages
- **Overview**: LEFT/RIGHT live state, wheel number, cameras, PLC, alerts list (warnings and errors of
  the last 7 days; planned restarts appear only in System > Alerts with the level filter "all").
- **Side pages** (LEFT / RIGHT): live image, detections, defects.
- **Defects**: list with images, wheel number, type, time.
- **Settings > LEFT/RIGHT > Inspection thresholds** (v0.12+): per check, see section 3. Saving restarts
  that side's inspection (wheel count lost until the next plate).
- **Settings > Installation folder**: makes the USB installer kit from this machine.
- **Tools**: copy frames of a time span; copy frames of one wheel number in a chosen revolution
  (only images still on disk, about the last 20 h).
- **System > Alerts**: all events with filters.

## 3. Checks and thresholds (defaults; per side)
| Check | Setting | Default |
|---|---|---|
| Wheel missing | frames without a wheel for a defect | 9 |
| | more frames than this = belt stopped (no defect) | 20 |
| Bolt check | candidate frames kept / pairs that must agree | 5 / 3 |
| | max time between frames of a pair | LEFT 300 ms / RIGHT 500 ms |
| | max distance between clip centres of a pair | LEFT 200 px / RIGHT 500 px |
| | dusty clip this close suppresses bolt missing | 50 px |
| | clip must be this far from the image edge (v0.13) | 20 px |
| Wheel skidding | magnet Y travel below this = skidding | 9 px |
| | frames of the same wheel measured | 3 |
| | longer gap restarts the measurement | LEFT 500 ms / RIGHT 1000 ms |
| | wheel must be this far from the image edge | 20 px |
| Duplicate defects | same wheel + type + side within | 24 h |
| | box size tolerance | 50 px |
| Sizes | minimum part size = 80 % of the learned normal size (auto-ROI) | 0.8 |
| Model | detection confidence | 0.5 |
Change values only with evidence (log numbers, defect images), one at a time, and note it in the site file.

## 4. Models
- Each side uses a model package `dpc_maskrcnn_<site or side>` with versions by date (e.g. 2026.12.09).
- A new model = only `model_final.pth` + class list `.json` (the config is standard Mask R-CNN R101 FPN).
- Package: `scripts/make_model_package.py`; switch: `supervisor.py model switch <name> <version> --confirm`;
  back: `supervisor.py model rollback <name> --confirm`. Only that side restarts.
- After a switch, watch the live view: wrong class order shows at once (wheels labelled as bolts, no
  plate, counter not moving) -> roll back.

## 5. Releases and updates
- All sites run tagged releases of one code line (v0.10, v0.11, v0.12, v0.13 ...); sites differ only by
  configuration. Each site file records its release.
- Update: `cd ~/INSIGHTZZ/code && git fetch -q --tags --force origin && git checkout -q v0.<n> && git describe --tags`,
  then `python3 scripts/render_config.py --check`, then at a quiet time
  `python3 scripts/render_config.py && sudo systemctl restart dpc-supervisor`.
- Roll back: check out the previous tag the same way.

## 6. Installation (new site), short
Prepared server (see 02_HARDWARE 6) + USB kit in `~/Documents/dpc_install/` (install.sh, Install DPC icon,
dpc_model.zip with .pth + classes.json, dpc_defaults.json with company secrets, never shared) ->
`bash ~/Documents/dpc_install/make_kit.sh` -> double-click **Install DPC** on the Desktop -> site name,
wheels per revolution, mail recipients -> automatic setup in the browser: Cameras, Model, Sides, PLC,
Mail, Apply, Commissioning. Stop any old capture/inspection programs at the Cameras step.
