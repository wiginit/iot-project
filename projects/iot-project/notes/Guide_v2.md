# Guide v2 — Offline Fingerprint Storage and SD Card Notes

Status: draft notes. Not applied to `proposal_v2.md` or `rab_v2.md` yet.

## Current direction

Use fingerprint-only offline mode. An offline scan is saved as pending. The server verifies or reviews it after the device is online again. Do not try to run face verification offline.

## Where fingerprint data is stored

Fingerprint templates are stored inside the AS608 sensor, not in the ESP32-S3 and not on the SD card.

| Part | What it stores | Role |
| --- | --- | --- |
| AS608 sensor | Enrolled fingerprint templates | Matches prints locally and returns a slot number. |
| ESP32-S3 | Slot-to-user cache, queue, settings | Sends commands to the AS608. It does not store fingerprint templates or run fingerprint matching. |
| SD card | Attendance records, face photos, and backup files | Keeps offline evidence and long queues. It does not replace the AS608 template memory. |

The MCU only sends a search command to the AS608 and receives the matching slot number. Fingerprint matching stays inside the sensor.

## Offline fingerprint flow

1. Lecturer presses MASUK or KELUAR.
2. AS608 scans and matches the fingerprint locally.
3. The sensor returns a slot number to the ESP32-S3.
4. The ESP32-S3 looks up the slot in its local user cache.
5. The device saves the event as `pending`.
6. OLED shows the lecturer name and “Tersimpan offline.”
7. Buzzer and LED use a different signal from online success.
8. When the device is online again, it uploads pending events to the server.
9. The server marks each event as verified or needs review.

Local anti-double check can still work offline. Keep the 4-minute rule if the device clock is valid.

## Face verification in offline mode

The ESP32-S3 cannot run face recognition and passive liveness. Offline mode uses fingerprint only and marks the event as pending face verification.

Two choices exist for the face evidence:

- Fingerprint-only offline, no photo. Simple and cheap. The dashboard marks the event as pending review.
- Save a face photo to the SD card. Upload the photo when online, then let the server verify it. Better evidence, but needs more storage and pin planning.

## Role of the SD card

The SD card is useful for the offline plan:

- Save offline attendance records as a backup queue.
- Save face photos for pending events.
- Keep a longer history when the network is down for days.
- Export logs or photos for debugging.

Use a 3.3 V SPI microSD module and a microSD card. The ESP32-S3 and OV2640 camera use many GPIO pins, so the pin map must be checked before adding the module. An SD card needs 4 SPI pins and 3.3 V power.

The AS608 still needs its internal memory for matching. The SD card cannot act as the sensor template memory. Some sensors may support template upload or backup, but normal matching still uses the sensor internal memory.

## Storage and time notes

- Internal flash with LittleFS can hold the local slot map and a small JSON event queue.
- One JSON event is about 200–500 bytes. About 1,000 events use 0.2–0.5 MB.
- Photos need much more space. A JPEG may be 20–50 KB, so 1,000 photos may use 20–50 MB.
- The ESP32-S3 internal clock keeps time during a WiFi outage if USB power stays on.
- If wall power can be lost, add an optional DS3231 RTC with a coin cell.
- Without an RTC, an event after power loss needs a server timestamp and an “uncertain time” flag.

## Sync rules

- Give every event a unique `event_id`.
- Save the event locally before sending it.
- Upload pending events in a batch when online.
- The server deletes duplicates using `event_id`.
- Delete an event from the device only after the server acknowledges it.
- If the queue is full, show an error. Do not silently drop old records.
- Keep enrollment online-only. Do not add or remove lecturers offline.

## Hardware and budget notes

- No extra mandatory hardware is needed for a JSON-only offline queue. Internal flash is enough.
- Recommended optional item: microSD module and card for offline face photos and longer backup.
- Optional item: DS3231 RTC with coin cell for valid time after power loss.
- Adding the SD module and RTC will increase cost. The current RAB is already Rp38.000 over the Rp400.000 limit, so these items need a budget decision before they go into `rab_v2.md`.

## Open decisions

- Should offline fingerprint attendance count as valid provisional attendance, or wait for face review?
- Does the offline queue need face photos on SD, or is fingerprint-only enough?
- Must timestamps survive a full power loss? If yes, add an RTC.
- How many offline days must the device support?
