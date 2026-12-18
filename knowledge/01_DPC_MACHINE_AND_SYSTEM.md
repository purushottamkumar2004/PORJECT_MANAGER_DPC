# 01. The DPC and our inspection system
Last updated 2026-12-18 (software release v0.13). Lines marked [fill in] are not recorded yet: ask Purushottam.

## 1. The machine we inspect
- **DPC**: the chain conveyor at the cement plant (Drive/Drag Pulley Chain conveyor; [fill in: the full
  name used with clients]). A **closed-loop chain** that rotates continuously and carries pans/buckets.
- Pans/buckets are fixed to the chain with **bucket clips**. Each clip is held by **nut-bolts**:
  a full clip has **2** nut-bolts, a half clip (at a joint) has **1**.
- The chain runs on **wheels** (rollers). One revolution has a fixed number of wheel positions per site
  (seen: 156, 170, 190; Tadipatri and Maihar = 190). Between two consecutive wheels there are about
  4-5 bucket clips.
- Other parts in view: **wheel stand** (fixed frame part, used as a reference), **wheel magnet** and
  **wheel bolt** on the wheel face (they show whether the wheel rotates), chain links, bottom chain,
  chain bolts and chain-bolt clips.
- Movement in the image is steady, one direction (left to right or right to left, per camera).
- Normal conditions: dust, grease, cement powder, reflections, changing daylight, vibration.

## 2. The starting-point plate (very important)
- A **rectangular metal plate fixed on the chain at one place**, installed by the client's mechanical
  team at our specified size and position ([fill in: standard drawing / dimensions / material]).
- Each time the plate passes a camera, one revolution is complete: the **wheel counter resets to 0**
  and a new cycle starts. This is how every wheel and clip gets its **position number**.
- **Without the plate the system does not inspect**: after every start it waits for the first plate.
  Defects could not be located and the client could not find the wheel to repair.
- If the plate is bent, covered with material, loose or removed, counting goes wrong (cycle restart
  defects, wrong wheel numbers) or inspection pauses.

## 3. How our system works (plain words)
1. **Capture**: two cameras (LEFT = CAM1, RIGHT = CAM2) each take about 4 images per second.
2. **Detection**: an AI model (Mask R-CNN on the GPU) finds the parts in every image: wheel, half wheel,
   plate, bucket clip, half bucket clip, nut-bolt, wheel magnet, wheel bolt, chain parts. Models are
   trained per site (sometimes per side) from that site's images.
3. **Wheel counting**: each new wheel moves the counter up; the plate resets it. Every image and every
   defect carries a **wheel number**.
4. **Checks** (each on/off and tunable per side in the UI):
   - **Nut-bolt missing in bucket clip**: a clip shows fewer bolts than expected, confirmed over several
     consecutive frames. Dusty clips and clips cut by the image edge are not judged.
   - **Wheel missing**: a wheel position without a wheel for several frames (default 9). A longer gap
     (more than 20 frames) is a **belt stop**, not a defect.
   - **Wheel skidding**: the wheel's magnet does not move up/down enough over a few frames: the wheel
     is not rotating (dragging).
   - **Cycle restart**: a revolution with fewer wheels than expected (plate seen too early, counting
     problem).
5. **Defect record**: wheel number, side, defect type, image with a red box, time. The same defect on the
   same wheel within 24 h is recorded once.
6. **Alerts**: defect images in the UI; **alert mails** to the client's list (can be switched off per
   site); a daily/threshold **disk mail**.
7. **Self-care**: a Supervisor starts and watches all programs and restarts them on failure. Cleanup
   deletes old images when the disk fills. The light is switched by the PLC; the camera cleaning is
   pulsed by the PLC when the view gets bad.
8. **Auto-ROI**: the system learns where each part normally appears and its normal size; it warns when
   detections drift ("the camera may have moved").

## 4. What a restart costs
Restarting the inspection (update, model change, threshold change, crash) loses the wheel count in
memory: inspection pauses until the plate passes again (up to one revolution). Plan updates at a quiet
time and tell the client if needed.

## 5. Defect names as the client sees them
| Name in images/mails | Meaning |
|---|---|
| Nut_Bolt_Missing_In_Bucket_Clip | one or both nut-bolts of a bucket clip not visible |
| WheelMissing | no wheel at a wheel position |
| Wheel skidding / magnet | wheel not rotating |
| Cycle restart | revolution counted short (plate / counting issue) |
