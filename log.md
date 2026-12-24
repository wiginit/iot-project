# Checkpoint log

> What are you changing in this commit? Write it under **Pending**, then save.
> The notes are attached to the checkpoint, added to the commit message, and
> moved into History. Use `node bin/checkpoint.js save "short label"`.

## Pending

<!-- Notes for the next checkpoint go here. -->

## History

### #41 · 2026-12-24 · translate Guide_v2 to Indonesian and add FAQ and Gap sections

Translate `notes/Guide_v2.md` into Indonesian (keeping the original title and natural English tech terms like `FAQ` and `Gap`), add the `FAQ` section covering ESP32-S3/Raspberry Pi connections to ESP32-CAM, AS608/R307 fingerprint sensor, microSD needs, and power distribution, and add the `Gap` section listing 17 compliance, technical, and documentation gaps.

**Files**
- `projects/iot-project/notes/Guide_v2.md` — 2,720 words (+1,438)

_26,905 words total (+1,438)_

---

### #40 · 2026-12-24 · fix v2 section 7.2/appendix and add team roles & work plan

Fix `proposal_v2.md` section 7.2 (move lab USB Type-C 5V 2A charger from new procurement to lab verification), `Lampiran: Referensi Teknis` (remove leftover PCF8574 datasheet and add ESP32-S3 DevKit datasheet), and add section `10. Pembagian Peran & Rencana Kerja Kelompok`.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 5,547 words (+256)

_25,467 words total (+256)_

---

### #39 · 2026-12-24 · add Plan B Raspberry Pi and mark lab USB charger Rp0

Add Plan B (Raspberry Pi 4/5 as main controller + local server reusing the same v2 BOM: ESP32-CAM via USB shield, AS608, OLED 0.96", buttons, LED) including wiring, pros, cons, 3-point pre-check checklist, and BOM table to `proposal_v2.md` (section 4.4), `rab_v2.md`, `notes/wiring.md`, and `notes/Guide_v2.md`. Mark the USB Type-C 5V 2A charger as available from the lab (Rp0) and recalculate mandatory totals to Rp296.700 (Rp316.700 with shipping, Rp83.300 under the Rp400.000 limit).

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 5,291 words (+490)
- `projects/iot-project/drafts/rab_v2.md` — 1,513 words (+555)
- `projects/iot-project/notes/Guide_v2.md` — 1,282 words (+47)
- `projects/iot-project/notes/wiring.md` — 1,220 words (+153)

_25,211 words total (+1,245)_

---

### #38 · 2026-12-24 · switch v2 to ESP32-S3 + ESP32-CAM UART and refine proposal

Update `proposal_v2.md`, `rab_v2.md`, `notes/wiring.md`, `notes/Guide_v2.md`, `outline.md`, and `notes/TODO.md` to use the lab's ESP32-S3 DevKit as the main controller and the ESP32-CAM OV2640 + ESP32-CAM-MB package as a dedicated UART camera module. Remove PCF8574 (-Rp12.000), optional PIR (-Rp20.000), and optional 5V white LED (-Rp10.000), map all peripherals directly to ESP32-S3 GPIOs, document used vs. unused ESP32-S3 GPIOs (9 used, ~14-18 free), restructure section 3 into normal flow, fingerprint subsystem, camera/FR ML subsystem, and exception flows (fallback & offline), add the 5-point pre-implementation checklist to section 7.1 of `proposal_v2.md`, and recalculate mandatory totals to Rp319.700 (Rp339.700 with shipping, Rp60.300 under the Rp400.000 limit) and optional items to Rp30.000.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 4,801 words (+158)
- `projects/iot-project/drafts/rab_v2.md` — 958 words (-138)
- `projects/iot-project/notes/Guide_v2.md` — 1,235 words (+35)
- `projects/iot-project/notes/TODO.md` — 836 words (+76)
- `projects/iot-project/notes/wiring.md` — 1,067 words (-83)
- `projects/iot-project/outline.md` — 347 words (+25)

_23,966 words total (+73)_

---

### #37 · 2026-12-23 · switch v2 to ESP32-CAM package and finalize wiring

Update proposal_v2.md, rab_v2.md, notes/wiring.md, and notes/Guide_v2.md for the ESP32-CAM OV2640 + ESP32-CAM-MB package (Rp31.700). Drop LDR and buzzer, remove ADS1115, and keep PCF8574 for buttons, LED, and optional PIR. Add final Fritzing wiring details for power, I2C pull-ups, PCF8574 address, AS608 UART, and upload/strapping checks. Recalculate mandatory components to Rp331.700 (Rp351.700 with shipping, Rp48.300 under the limit) and optional items to Rp60.000. Keep the fingerprint-only offline mode and no-SD design.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 4,643 words (+766)
- `projects/iot-project/drafts/rab_v2.md` — 1,096 words (+147)
- `projects/iot-project/notes/Guide_v2.md` — 1,200 words (+353)
- `projects/iot-project/notes/wiring.md` — 1,150 words (+669)

_23,893 words total (+1,935)_

---

### #36 · 2026-12-23 · add offline fingerprint-only mode to v2 proposal

Apply fingerprint-only offline mode to proposal_v2.md: AS608 matches fingerprints locally, ESP32-S3 keeps a slot cache and a pending attendance queue in internal LittleFS, with no SD card and no offline face photos. Pending events sync when online and are marked for admin review. Update Guide_v2.md status, budget note, and decisions to match the current stage.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 3,877 words (+737)
- `projects/iot-project/notes/Guide_v2.md` — 847 words (+62)

_21,958 words total (+799)_

---

### #35 · 2026-12-23 · update v2 for combination 1 and offline guide

Switch proposal_v2.md and rab_v2.md to PLAN.md section 5.5 combination 1: ESP32-S3 DevKit from lab, AS608 fingerprint sensor, OV2640 camera, OLED 0.96", LDR from lab, and a single building. Use the provided AS608 store link and price Rp180.000. Add USB-C 5V 2A wall power as the main supply (Rp23.000) and keep a battery pack as an optional alternative (Rp30.000). Make the buzzer optional (Rp10.000) because the OLED already shows the status. Totals become Rp408.000 for mandatory components and Rp428.000 including shipping, which is Rp28.000 over the Rp400.000 limit. Add notes/Guide_v2.md for the offline fingerprint and SD card notes and mention it in notes/TODO.md. Split the combined Mekanik and Perakitan rows in rab_v2.md into one row per item, keeping the same subtotals.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 3,140 words (-161)
- `projects/iot-project/drafts/rab_v2.md` — 949 words (-673)
- `projects/iot-project/notes/Guide_v2.md` — 785 words (+785)
- `projects/iot-project/notes/TODO.md` — 760 words (+23)

_21,159 words total (-26)_

---

### #34 · 2026-12-23 · update v2 proposal and RAB to one building

Apply notes/PLAN.md section 6 to proposal_v2.md and rab_v2.md: change the scope from 2 buildings to 1 building (Lobby Gedung A), update the device count and quantities, remove the spare R503 sensor and spare XIAO board, and recalculate all RAB subtotals and totals. Keep the existing Pi 4, Pi 5, and XIAO platform options for now.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 3,301 words (-20)
- `projects/iot-project/drafts/rab_v2.md` — 1,622 words (-53)

_21,185 words total (-73)_

---

### #33 · 2026-12-23 · detail 1-building and spare-item costs in PLAN

Update PLAN.md: detailed 1-building cost table and spare-item removal table with estimated savings.

**Files**
- `projects/iot-project/notes/PLAN.md` — 2,060 words (+481)

_21,258 words total (+481)_

---

### #32 · 2026-12-23 · expand hardware alternatives in PLAN

Expand PLAN.md section 5 with detailed hardware alternatives (board, fingerprint, camera, display, combinations, pros/cons) and cheaper options; add note that format.md is a guide and must not be edited.

**Files**
- `projects/iot-project/notes/PLAN.md` — 1,579 words (+646)
- `projects/iot-project/notes/TODO.md` — 737 words (+6)

_20,777 words total (+652)_

---

### #31 · 2026-12-23 · add PLAN and document backup

Add notes/PLAN.md with detailed fix plan; cross-reference PLAN.md from TODO.md and outline.md; document drafts/copy/ as read-only backup.

**Files**
- `projects/iot-project/drafts/copy/proposal_v2.md` — 3,321 words (+3,321)
- `projects/iot-project/drafts/copy/rab_v2.md` — 1,675 words (+1,675)
- `projects/iot-project/notes/PLAN.md` — 933 words (+933)
- `projects/iot-project/notes/TODO.md` — 731 words (+26)
- `projects/iot-project/outline.md` — 322 words (+5)

_20,125 words total (+5,960)_

---

### #30 · 2026-12-23 · add TODO and update outline

Add notes/TODO.md with detailed fixes for proposal_v2/rab_v2 to match format.md; update outline.md with proposal v2 details and status.

**Files**
- `projects/iot-project/notes/TODO.md` — 705 words (+705)
- `projects/iot-project/outline.md` — 317 words (+150)

_14,165 words total (+855)_

---

### #29 · 2026-12-23 · add proposal v2 and budget

Add second proposal variant (proposal_v2.md) and budget (rab_v2.md); reformat rab_v2.md as Markdown tables; add v2-related notes to wiring.md, biometrik-tunggal.md, and kelompok.md.

**Files**
- `projects/iot-project/drafts/proposal_v2.md` — 3,321 words (+3,321)
- `projects/iot-project/drafts/rab_v2.md` — 1,675 words (+1,675)
- `projects/iot-project/final/proposal.md` — 1,224 words (-10)
- `projects/iot-project/notes/biometrik-tunggal.md` — 551 words (+127)
- `projects/iot-project/notes/kelompok.md` — 491 words (+57)
- `projects/iot-project/notes/wiring.md` — 481 words (+351)

_13,310 words total (+5,521)_

---

### #28 · 2026-12-09 · checkpoint latest proposal edits

Checkpoint user's latest proposal edits; re-export PDF/DOCX.

**Files**
- `projects/iot-project/final/proposal.md` — 1,234 words (+1)

_7,789 words total (+1)_

---

### #27 · 2026-12-09 · add plantuml user flow

Add PlantUML user flow for architecture data flow in final/proposal.md.

**Files**
- `projects/iot-project/final/proposal.md` — 1,233 words (+5)

_7,788 words total (+5)_

---

### #26 · 2026-12-09 · clean up architecture diagrams

Clean up architecture diagrams in final/proposal.md (keep taskflow image) and re-export PDF/DOCX.

**Files**
- `projects/iot-project/final/proposal.md` — 1,228 words (-2)

_7,783 words total (-2)_

---

### #25 · 2026-12-09 · add image support to docx exporter

Update make_docx.py to embed images (taskflow.png) in DOCX export.

**Files**
- `projects/iot-project/drafts/main.md` — 4 words (0)
- `projects/iot-project/drafts/proposal.md` — 1,230 words (0)
- `projects/iot-project/final/proposal.md` — 1,230 words (0)
- `projects/iot-project/format.md` — 1,500 words (0)
- `projects/iot-project/notes/biometrik-tunggal.md` — 424 words (0)
- `projects/iot-project/notes/kelompok.md` — 434 words (0)
- `projects/iot-project/notes/masalah.md` — 255 words (0)
- `projects/iot-project/notes/notes.md` — 2,386 words (0)
- `projects/iot-project/notes/wiring.md` — 130 words (0)
- `projects/iot-project/outline.md` — 167 words (0)
- `projects/iot-project/README.md` — 25 words (0)

_7,785 words total (0)_

---

### #24 · 2026-12-09 · add taskflow image to proposal

Add taskflow.png reference to proposal and re-export PDF/DOCX.

**Files**
- `projects/iot-project/drafts/proposal.md` — 1,230 words (+1)
- `projects/iot-project/final/proposal.md` — 1,230 words (+1)

_7,785 words total (+2)_

---

### #23 · 2026-12-09 · add plantuml codeblock

Add PlantUML architecture codeblock to proposal (keeping Mermaid); sync draft; re-export PDF/DOCX.

**Files**
- `projects/iot-project/drafts/proposal.md` — 1,229 words (+75)
- `projects/iot-project/final/proposal.md` — 1,229 words (+75)

_7,783 words total (+150)_

---

### #22 · 2026-12-09 · expand architecture section

Expand section 3 architecture with layered detail, data flow, communication, security, and Mermaid diagram.

**Files**
- `projects/iot-project/drafts/proposal.md` — 1,154 words (+102)
- `projects/iot-project/final/proposal.md` — 1,154 words (+102)

_7,633 words total (+204)_

---

### #21 · 2026-12-09 · add docx exporter helper

Add optional DOCX exporter helper (lib/make_docx.py) and document it in AGENTS.md useful commands.

**Files**
- `projects/iot-project/drafts/main.md` — 4 words (0)
- `projects/iot-project/drafts/proposal.md` — 1,052 words (0)
- `projects/iot-project/final/proposal.md` — 1,052 words (0)
- `projects/iot-project/format.md` — 1,500 words (0)
- `projects/iot-project/notes/biometrik-tunggal.md` — 424 words (0)
- `projects/iot-project/notes/kelompok.md` — 434 words (0)
- `projects/iot-project/notes/masalah.md` — 255 words (0)
- `projects/iot-project/notes/notes.md` — 2,386 words (0)
- `projects/iot-project/notes/wiring.md` — 130 words (0)
- `projects/iot-project/outline.md` — 167 words (0)
- `projects/iot-project/README.md` — 25 words (0)

_7,429 words total (0)_

---

### #20 · 2026-12-09 · refine pin mapping and wiring notes

Refine proposal section 4 with detailed ESP32-S3 pin mapping; sync wiring notes; remove servo; component/power updates already noted separately.

**Files**
- `projects/iot-project/drafts/proposal.md` — 1,052 words (+91)
- `projects/iot-project/final/proposal.md` — 1,052 words (+91)
- `projects/iot-project/notes/wiring.md` — 130 words (+14)

_7,429 words total (+196)_

---

### #19 · 2026-12-09 · add power budget and stabilization notes

Add power budget (est. 400-500 mA peak) and power-supply stabilization notes to notes and proposal; re-export PDF/DOCX.

**Files**
- `projects/iot-project/drafts/proposal.md` — 961 words (+45)
- `projects/iot-project/final/proposal.md` — 961 words (+45)
- `projects/iot-project/notes/notes.md` — 2,386 words (+135)
- `projects/iot-project/notes/wiring.md` — 116 words (+116)

_7,233 words total (+341)_

---

### #18 · 2026-12-09 · clarify heartbeat wording

Clarify 'heartbeat status tiap 60 detik' wording in proposal (status ping, not data fetch); re-export PDF.

**Files**
- `projects/iot-project/drafts/proposal.md` — 916 words (+11)
- `projects/iot-project/final/proposal.md` — 916 words (+11)

_6,892 words total (+22)_

---

### #17 · 2026-12-09 · remove unnecessary sensors

Remove unnecessary temperature/light sensor references (examples from format.md) from proposal; sync draft; re-export PDF.

**Files**
- `projects/iot-project/drafts/proposal.md` — 905 words (-8)
- `projects/iot-project/final/proposal.md` — 905 words (-8)

_6,870 words total (-16)_

---

### #16 · 2026-12-09 · refine proposal formatting

Refine final/proposal.md formatting: convert syarat-minimum and roles to tables, fix component duplicates, reorder sections; re-export PDF.

**Files**
- `projects/iot-project/drafts/proposal.md` — 913 words (+150)
- `projects/iot-project/final/proposal.md` — 913 words (+913)
- `projects/iot-project/outline.md` — 167 words (+158)

_6,886 words total (+1,221)_

---

### #15 · 2026-12-09 · clarify hysteresis PIR dependency

Clarify in drafts/proposal.md that motion-duration wake/sleep rule applies only with PIR/camera motion.

**Files**
- `projects/iot-project/drafts/proposal.md` — 763 words (-6)
- `projects/iot-project/notes/notes.md` — 2,251 words (+24)

_5,665 words total (+18)_

---

### #14 · 2026-12-09 · simplify hysteresis explanation

Simplify hysteresis explanation in notes/notes.md with ON/OFF table (ON 20, OFF 25, deadband).

**Files**
- `projects/iot-project/drafts/proposal.md` — 769 words (+67)
- `projects/iot-project/notes/notes.md` — 2,227 words (+425)

_5,647 words total (+492)_

---

### #13 · 2026-12-09 · update proposal power and hysteresis

Update drafts/proposal.md: add power management and hysteresis/PIR sections; add optional PIR to components.

**Files**
- `projects/iot-project/drafts/proposal.md` — 702 words (+141)

_5,155 words total (+141)_

---

### #12 · 2026-12-09 · add hysteresis and PIR note

Add hysteresis & PIR (optional) clarification to notes/notes.md.

**Files**
- `projects/iot-project/notes/notes.md` — 1,802 words (+65)

_5,014 words total (+65)_

---

### #11 · 2026-12-09 · add power management notes

Add power management (sleep/wake, peripheral power control, battery safety) section to notes/notes.md.

**Files**
- `projects/iot-project/drafts/proposal.md` — 561 words (+33)
- `projects/iot-project/notes/notes.md` — 1,737 words (+398)

_4,949 words total (+431)_

---

### #10 · 2026-12-09 · add draft proposal

Add drafts/proposal.md: draft proposal for IoT attendance (problem, requirements, architecture, data, security, components, roles, plan).

**Files**
- `projects/iot-project/drafts/proposal.md` — 528 words (+528)

_4,518 words total (+528)_

---

### #9 · 2026-12-09 · add problem-statement note

Add notes/masalah.md: problem statement for campus attendance (lecturers/staff forgetting/skipping check-in).

**Files**
- `projects/iot-project/notes/masalah.md` — 255 words (+255)

_3,990 words total (+255)_

---

### #8 · 2026-12-09 · add single-biometric comparison note

Add notes/biometrik-tunggal.md comparing fingerprint-only vs face-recognition-only (workflow, sensor req, pros/cons).

**Files**
- `projects/iot-project/notes/biometrik-tunggal.md` — 424 words (+424)
- `projects/iot-project/notes/notes.md` — 1,339 words (+165)

_3,735 words total (+589)_

---

### #7 · 2026-12-09 · refine workflow task division

Refine notes/kelompok.md into workflow-labeled groups (Fritzing vs real hardware, PlatformIO vs backend, dashboard vs UX) with pairs jointly responsible.

**Files**
- `projects/iot-project/notes/kelompok.md` — 434 words (+33)

_3,146 words total (+33)_

---

### #6 · 2026-12-09 · rebalance task division

Rebalance notes/kelompok.md into 5 distinct one-member roles; shared responsibilities remain for all.

**Files**
- `projects/iot-project/notes/kelompok.md` — 401 words (-28)

_3,113 words total (-28)_

---

### #5 · 2026-12-09 · revise technical task division

Revise notes/kelompok.md: merge firmware+security (2 members), procurement/testing/report by all; add technical context (PlatformIO, .cpp, Fritzing).

**Files**
- `projects/iot-project/notes/kelompok.md` — 429 words (+429)

_3,141 words total (+429)_

---

### #4 · 2026-12-09 · expand attendance architecture notes

Expand notes/notes.md with architecture (edge/fog/cloud), process flow, considerations, and resolved open questions for the attendance project.

**Files**
- `projects/iot-project/notes/notes.md` — 1,174 words (+867)

_2,712 words total (+867)_

---

### #3 · 2026-12-09 · add attendance project notes

Add attendance (absensi) project notes with fingerprint and camera scanner idea to projects/iot-project/notes/notes.md.

**Files**
- `projects/iot-project/notes/notes.md` — 307 words (+299)

_1,845 words total (+299)_

---

### #2 · 2026-12-09 · refine format.md formatting

Reformat projects/iot-project/format.md into Markdown headings, tables, and lists without changing wording.

**Files**
- `projects/iot-project/drafts/main.md` — 4 words (+4)
- `projects/iot-project/format.md` — 1,500 words (+1,500)
- `projects/iot-project/notes/notes.md` — 8 words (+8)
- `projects/iot-project/outline.md` — 9 words (+9)
- `projects/iot-project/README.md` — 25 words (+25)

_1,546 words total (+1,546)_

---

### #1 · 2026-12-09 · init

Initial commit of the checkpoint CLI, templates, and project scaffolding.

_No project files yet._

_0 words total (0)_

---
