# Pembagian Tugas Kelompok — IoT Absensi

Proyek: Absensi pintar (sidik jari + kamera)  
Anggota: 6 orang  
Konteks teknis: firmware ditulis di **PlatformIO (VSCode)** dalam file **.cpp/.h**, rangkaian direncanakan di **Fritzing** sebelum dirakit nyata.  
Pengadaan, integrasi sistem, dokumentasi teknis, testing, dan laporan adalah tanggung jawab **semua anggota**.

## Anggota 1 & 2 — Hardware (dikerjakan bersama)

Bertanggung jawab bersama atas desain dan build rangkaian.

**Fritzing (desain & perencanaan):**
- Desain skematik: pin mapping ESP32-S3, sensor, kamera, buzzer, LED, LCD/OLED, power.
- Rancangan power (USB/baterai) dan pembagian rail.
- Dokumentasi pin map dan skema.

**Hardware nyata (build & pengujian):**
- Rakit rangkaian di breadboard/PCB, cek koneksi dan noise.
- Casing/enclosure, mounting, akses port USB/tombol.
- Pengukuran arus (multimeter) dan estimasi umur baterai.
- Keselamatan: jika ada relay 220 V, wiring tertutup, terminal block, cek dosen/asisten.

## Anggota 3 & 4 — Firmware & Backend/Keamanan (dikerjakan bersama)

Bertanggung jawab bersama atas firmware perangkat dan backend/keamanan server.

Stack: PlatformIO, C++ (.cpp/.h), ESP32-S3, MQTT/HTTP, TLS.

**PlatformIO (firmware perangkat):**
- Struktur proyek: `src/main.cpp`, `lib/`, `include/`, `platformio.ini`.
- Driver: sensor fingerprint (R307/AS608) via UART, modul kamera (OV2640).
- Deep sleep/wake (timer + interrupt), watchdog.
- Komunikasi: WiFi (WiFiMulti), MQTT (PubSubClient) atau HTTPClient; payload JSON (ArduinoJson).
- Reconnect otomatis, retry dengan backoff, buffer offline di SPIFFS/LittleFS.
- Manajemen sandi/token di NVS (Preferences), tidak hardcode.
- OTA update (opsional) dan versioning.

**Backend & keamanan (server):**
- Broker/server (lokal/cloud), TLS + login.
- Endpoint API: absensi, user, liveness (jika server-side).
- Penyimpanan data dan template wajah (embedding).
- Autentikasi admin dan otorisasi pendaftaran user.
- Keamanan: sertifikat CA, token API, enkripsi data biometrik.

## Anggota 5 & 6 — Dashboard & UX (dikerjakan bersama)

Bertanggung jawab bersama atas dashboard dan pengalaman pengguna.

**Dashboard (implementasi):**
- Dashboard web (HTML/JS atau framework ringan) dua arah via MQTT/WebSocket/HTTP.
- Tampilan data sensor, status online/offline, kontrol aktuator.
- Visualisasi riwayat/tren kehadiran.

**UX (pengujian & perbaikan):**
- Uji UX (bisa dipakai orang lain tanpa diajari panjang).

## Tanggung Jawab Semua Anggota

- **Pengadaan**: daftar komponen final + harga + link toko; cek anggaran (max Rp400.000/kelompok, termasuk ongkir); pengadaan lewat program studi.
- **Integrasi sistem**: firmware ↔ backend ↔ dashboard (end-to-end).
- **Dokumentasi teknis**: README, pin map, skema Fritzing, cara build/flash, `platformio.ini`.
- **Testing**: uji gangguan (WiFi/server putus, sensor gagal), uji kualitas sistem IoT, pengukuran daya.
- **Laporan akhir**: perubahan dari proposal, hasil uji, pembagian kerja; repo rapi.

## Catatan koordinasi

- Semua anggota ikut proposal dan rancangan data/keamanan.
- Git (satu repo), tanpa sandi/token di kode; gunakan NVS/secrets.
- Sinkronisasi rutin (mis. 2x seminggu) untuk integrasi.
- Pembagian bisa diubah sesuai proyek, tulis final di formulir usulan/proposal.

## Catatan: Proposal v2 memakai model peran yang berbeda

Catatan: file ini membahas alur kerja build (workflow pengerjaan) kelompok, bukan pengguna sistem. Proposal v2 (`drafts/proposal_v2.md`) memakai peran berbasis aktor (dosen, admin/akademik, perangkat gedung A & B, server lokal kampus), bukan pembagian 6 orang di atas. Jika proposal v2 yang dipakai, sesuaikan pembagian tugas dengan peran aktor tersebut.