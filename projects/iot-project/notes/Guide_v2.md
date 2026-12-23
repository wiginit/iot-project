# Guide v2 — Offline Fingerprint Storage and SD Card Notes

Status: applied to `proposal_v2.md` and `rab_v2.md` for the ESP32-CAM OV2640 + ESP32-CAM-MB package. This stage uses no SD card and no RTC. LDR and buzzer are not used.

## Current direction

Use fingerprint-only offline mode. An offline scan is saved as pending. After the device is online again, the server records it for admin review. Do not try to run face verification offline.

Current hardware: ESP32-CAM (ESP32-S, 4 MB PSRAM, 4 MB flash) with OV2640 onboard and ESP32-CAM-MB shield, AS608 fingerprint sensor, OLED 0.96", PCF8574, 2 push buttons, and an LED. The onboard microSD slot is left empty. LDR and buzzer are not part of this stage.

## Where fingerprint data is stored

Fingerprint templates are stored inside the AS608 sensor, not in the ESP32-CAM and not on the SD card.

| Part | What it stores | Role |
| --- | --- | --- |
| AS608 sensor | Enrolled fingerprint templates | Matches prints locally and returns a slot number. |
| ESP32-CAM | Slot-to-user cache, pending queue, settings in internal LittleFS | Sends commands to the AS608. It does not store fingerprint templates or run fingerprint matching. |
| microSD slot onboard | Not used in this stage | Left empty. SD pins include GPIO 2, 4, 12, 13, 14, and 15. GPIO 2, 4, 13, 14, and 15 serve the AS608, flash LED, and I2C bus; GPIO 12 is left unused. |

The MCU only sends a search command to the AS608 and receives the matching slot number. Fingerprint matching stays inside the sensor.

## Offline fingerprint flow

1. Lecturer presses MASUK or KELUAR.
2. AS608 scans and matches the fingerprint locally.
3. The sensor returns a slot number to the ESP32-CAM.
4. The ESP32-CAM looks up the slot in its local user cache.
5. The device saves the event as `pending`.
6. OLED shows the lecturer name and “Tersimpan offline.”
7. LED uses a different signal from online success.
8. When the device is online again, it uploads pending events to the server.
9. The server records each event as pending and marks it for admin review.

Local anti-double check can still work offline. Keep the 4-minute rule if the device clock is valid.

## Face verification in offline mode

The ESP32-CAM cannot run face recognition and passive liveness. Offline mode uses fingerprint only, saves no photo, and marks the event as pending admin review.

Two choices exist for the face evidence:

- Fingerprint-only offline, no photo. Simple and cheap. The dashboard marks the event as pending review.
- Save a face photo to the SD card. Upload the photo when online, then let the server verify it. Better evidence, but needs more storage and a new pin plan.

## Role of the SD card

- ESP32-CAM has a built-in microSD slot, but this stage does not use it.
- The SD pins overlap with the current pin map: the slot uses GPIO 2, 4, 12, 13, 14, and 15. GPIO 2, 4, 13, 14, and 15 serve AS608 UART, flash LED, and the I2C bus; GPIO 12 is left unused. Enabling SD would conflict with these functions.
- The offline queue stays in internal LittleFS. No photo is saved offline.
- In a later stage, a microSD card could store offline face photos or a longer log. That needs a new pin plan and testing.
- The AS608 still needs its internal memory for matching. The SD card cannot act as the sensor template memory. Some sensors may support template upload or backup, but normal matching still uses the sensor internal memory.

Inserting a microSD card is not part of this stage. Keep the slot empty.

## Storage and time notes

- ESP32-CAM has 4 MB flash. The plan uses a LittleFS partition of about 1–1.5 MB; the final size is set after the firmware size is known. The 4 MB PSRAM is used for camera frame buffers, not for LittleFS.
- One JSON event is about 200–500 bytes. About 1,000 events use 0.2–0.5 MB. With filesystem overhead, 1 MB holds about 1,700–2,600 events; 1–1.5 MB holds about 1,700–3,900 events, or about 17–39 days at 100 events per day.
- Photos need much more space. A JPEG may be 20–50 KB, so 1,000 photos may use 20–50 MB and need an SD card.
- The ESP32-CAM internal clock keeps time during a WiFi outage if USB power stays on.
- If wall power can be lost, add an optional DS3231 RTC with a coin cell in a later stage.
- Without an RTC, an event after power loss needs a server timestamp and an “uncertain time” flag.
- ESP32-CAM, camera, and WiFi can draw more than 300 mA at peak. Use a 5V 2A adaptor and a short, good cable.

## Sync rules

- Give every event a unique `event_id`.
- Save the event locally before sending it.
- Upload pending events in a batch when online.
- The server deletes duplicates using `event_id`.
- Delete an event from the device only after the server acknowledges it.
- If the queue is full, show an error. Do not silently drop old records.
- Keep enrollment online-only. Do not add or remove lecturers offline.

## Hardware and budget notes

- Current implementation needs no SD card and no RTC. The offline queue uses internal flash with LittleFS (about 1–1.5 MB partition is enough for weeks of JSON events for 50 lecturers).
- LDR, ADS1115, and buzzer are not used in this stage. P3 on the PCF8574 is left free.
- Board and camera: ESP32-CAM OV2640 + shield ESP32-CAM-MB, Rp31.700.
- PCF8574 (Rp12.000) is a mandatory addition because the ESP32-CAM header has few free GPIOs for 2 buttons, LED, and optional PIR.
- Mandatory components: Rp331.700. With Rp20.000 shipping, total is Rp351.700. This is under the Rp400.000 limit by Rp48.300.
- Optional items total Rp60.000 (PIR, battery pack, lamp). With the adapter and battery pack, total is about Rp381.700; with battery replacing the adapter, about Rp358.700; with all optional items, about Rp411.700 (over the limit by Rp11.700). The Rp30.000 battery pack needs a 5V boost module or a 5V power bank; that cost is not included.
- A microSD card and DS3231 RTC remain optional for a later stage, for offline face photos and valid time after power loss. They are not in `rab_v2.md`.
- Compliance note: `format.md` requires an ESP32-S3 DevKit from the lab. Confirm the ESP32-CAM choice with the lecturer or assistant before finalization.
- Sensor note: without LDR, the system uses fingerprint and camera as its two sensors. Confirm with the lecturer that this meets the “two different measured quantities” requirement.

## Decisions

Resolved for this stage:

- Board: ESP32-CAM OV2640 onboard + ESP32-CAM-MB shield, with PCF8574 for buttons, LED, and optional PIR.
- Fingerprint-only offline mode; no face photos offline.
- LDR and buzzer are not used.
- Queue and slot cache on internal LittleFS; no SD card; onboard SD slot stays empty.
- Offline events are marked pending and reviewed when online.
- No RTC in this stage; time is synced when online and uncertain time is flagged.

Still open for a later stage:

- Should offline fingerprint attendance count as valid provisional attendance, or wait for admin review?
- Does a later stage need face photos on SD or an RTC?
