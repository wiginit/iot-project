# Outline — IoT-project

1. Sistem absensi IoT (sidik jari + kamera) untuk kampus (dosen/petugas).
2. Verifikasi ganda: sidik jari (wajib) + wajah (opsional/nilai plus).
3. Arsitektur hybrid: edge (ESP32-S3) + fog (gateway, opsional) + cloud/server.
4. Komunikasi: WiFi + MQTT (TLS) / HTTP (HTTPS), payload JSON.
5. Hemat daya: deep sleep + wake (tombol/PIR/timer), power-gate periferal.
6. Ketahanan: reconnect otomatis, buffer offline, status error.
7. Dashboard: data, status online/offline, kontrol, visualisasi tren.
8. Liveness & pass-by face sebagai fallback (threshold, multi-frame, manual fallback).

## Pembagian peran (6 orang)

- Anggota 1 & 2 — Hardware: desain (Fritzing) + build (rakit, casing, pengukuran, keselamatan).
- Anggota 3 & 4 — Firmware & Backend/Keamanan: PlatformIO/.cpp, komunikasi, server, TLS, API.
- Anggota 5 & 6 — Dashboard & UX: dashboard dua arah, visualisasi, uji UX.

Pengadaan, integrasi, dokumentasi, testing, laporan: semua anggota.

## Open questions

- Threshold wajah (FAR/FRR) dan kondisi pencahayaan.
- Kapasitas sidik jari modul (R307/AS608).
- Retensi foto bukti (privasi).
- Apakah perlu PIR (opsional) untuk wake berbasis gerakan.