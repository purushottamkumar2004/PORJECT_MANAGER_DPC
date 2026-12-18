# 02. Hardware
Last updated 2026-12-18. Company standard first; site differences are in `sites/<site>.md`.
[fill in] = not recorded yet.

## 1. Overview
```
 DPC chain  ->  LEFT camera (CAM1) + RIGHT camera (CAM2)  + lights + cleaning nozzle/wiper
                    |  GigE Ethernet (camera network 192.168.1.x)
                    v
            DPC server (Linux GPU workstation)  <-- Modbus TCP -->  PLC panel (light, cleaning, conveyor status)
                    |  plant / internet network
                    v
            alert mails (Microsoft 365), updates, remote support
```

## 2. Cameras
| Item | Standard / seen at sites |
|---|---|
| Count and naming | 2 per DPC: **CAM1 = LEFT**, **CAM2 = RIGHT** (side as seen from the camera image) |
| Makes | **Basler** (software: pylon / pypylon) or **FLIR Blackfly S** (e.g. BFS-PGE-23S3C; software: Spinnaker / PySpin); some sites mixed (Hirmi: 1 Basler + 1 FLIR) |
| Interface | GigE Vision (Ethernet, PoE or separate power [fill in per site]) |
| Resolution | 1920x1080 or 1280x1024 (Tadipatri LEFT 1280x1024) |
| Frame rate | **4 fps** (company default) |
| Exposure | company default **5000 us**; tuned per site (Tadipatri 1500/2000 us, Maihar 15000/12000 us) |
| Rotation | 0 (no rotation) by default |
| FLIR settings | interface "GEV Interface 1", throughput 19662239 bytes/s |
| IP addresses | fixed per camera on the camera network, e.g. 192.168.1.102/.103 (Tadipatri), 192.168.1.1/.2 (Dhar) |
| Identification | by **serial number** (on the camera label; the setup detects it) |
| Lens / mounting distance | [fill in: lens focal length, distance to chain, angle] |

Notes:
- At some sites **both cameras share one Ethernet port/switch** on the server: if both stop together,
  check that port, cable and switch first.
- A camera can only be opened by one program: an old capture program still running blocks the new one.
- Dust on the glass, a moved camera or a changed angle directly cause false defects; the UI warns when
  detections drift.

## 3. Lighting
- Lights in front of the cameras so images look the same day and night. Switched ON/OFF by the PLC
  (light register, 1 = ON). [fill in: type, wattage, count per side]
- Too much light -> reflections on clips; too little -> dark bolts (both cause false "bolt missing").

## 4. Camera cleaning mechanism
- Cleans the camera glass when the view gets dusty: the software sends a **pulse (about 10 s) through
  the PLC** (cleaning register). [fill in: air-blow nozzle or wiper per site, air supply pressure]

## 5. PLC
| Item | Company standard |
|---|---|
| Protocol | **Modbus TCP**, port 502 (most sites). Some sites **Siemens S7** (Dhar; not yet supported by the new software) |
| IP | **192.168.1.5** (Maihar 192.168.2.5) |
| Light register | **4109**, write 1 = ON, 0 = OFF |
| Cleaning register | **4106**, 1 = ON (pulse ~10 s), 0 = OFF |
| Conveyor status | **4098** (read: running / stopped) |
These defaults were given to the hardware team to keep fixed on every new panel. If a site differs,
record it in its site file.

## 6. Server (DPC server)
| Item | Standard |
|---|---|
| Machine | Linux GPU workstation, e.g. **HP Z2 Tower G9** |
| GPU | NVIDIA (e.g. **RTX 3060 12 GB**) |
| Disk | large SSD/NVMe (Tadipatri 938 GB); images are kept about 20 h, cleanup starts at 75 % full |
| OS | **Ubuntu 22.04**, Python 3.10 (Ubuntu 20.04 / Python 3.8 is not supported: Narmada) |
| Prepared software (delivered installed) | NVIDIA driver + CUDA, torch, detectron2 (standard place `~/Documents/detectron2`), Basler pylon and/or FLIR Spinnaker, MySQL server (root with the company-standard password), Firefox |
| Installed by our installer | DPC code, mosquitto (MQTT), small Python libraries, boot service, kiosk screen |
| Network | 2 sides: camera network (192.168.1.x with the PLC) and plant/internet network (updates, mail) |
| Runs | 24x7; restarts itself after power loss (boot service) |

## 7. What the client provides (hardware side)
- Camera, light and cleaning **mounting** at our positions; rigid, no vibration; access for cleaning.
- **Power** for server, cameras, lights; UPS recommended [fill in: standard UPS rating].
- **PLC** wiring for light, cleaning, conveyor status at the standard registers, or their PLC engineer.
- **Network**: cable from server to PLC/cameras; internet (or a plan for offline operation).
- Compressed **air** for the cleaning nozzle where used.
- The **starting-point plate** on the chain.

## 8. Spare parts and tools to carry on a visit
[fill in: standard kit, e.g. spare GigE cable, PoE injector, USB stick with the installer kit, laptop,
lens cloth, Allen keys, camera mounting screws]
