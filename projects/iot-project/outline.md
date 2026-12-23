# Outline — IoT-project

1. Sistem absensi IoT (sidik jari + kamera) untuk kampus (dosen/petugas); v2 menargetkan 2 gedung (lobby A & B), ±50 dosen, absen masuk/keluar per kedatangan.
2. Verifikasi ganda: sidik jari (wajib, R307/AS608 atau R503) + wajah (opsional/nilai plus, passive liveness).
3. Arsitektur hybrid: edge (ESP32-S3 / Raspberry Pi / XIAO) + fog (gateway, opsional) + cloud/server lokal kampus.
4. Komunikasi: WiFi + MQTT (TLS) / HTTP (HTTPS), payload JSON; v2 memakai REST API di server lokal.
5. Hemat daya: deep sleep + wake (tombol/PIR/timer), power-gate periferal; pass-by face (kamera selalu on) bertentangan dengan deep sleep.
6. Ketahanan: reconnect otomatis, buffer offline (SPIFFS), status error; v2 menambah anti-dobel 4 menit dan timeout tombol 15 detik.
7. Dashboard: data, status online/offline, kontrol, visualisasi tren; v2 menambah rekap harian/bulanan dan ekspor PDF/CSV.
8. Liveness & pass-by face sebagai fallback (threshold, multi-frame voting, manual fallback); v2 memakai passive liveness dan fallback face-only jika sidik jari gagal 3x.

## Pembagian peran (6 orang)

Catatan: `format.md` menyebut "Kelompok 3 orang per kelompok". Sesuaikan dengan jumlah anggota kelompok yang sebenarnya.

- Anggota 1 & 2 — Hardware: desain (Fritzing) + build (rakit, casing, pengukuran, keselamatan).
- Anggota 3 & 4 — Firmware & Backend/Keamanan: PlatformIO/.cpp, komunikasi, server, TLS, API.
- Anggota 5 & 6 — Dashboard & UX: dashboard dua arah, visualisasi, uji UX.

Pengadaan, integrasi, dokumentasi, testing, laporan: semua anggota.

## Open questions

- Threshold wajah (FAR/FRR) dan kondisi pencahayaan.
- Kapasitas sidik jari modul (R307/AS608 atau R503).
- Retensi foto bukti (privasi).
- Apakah perlu PIR (opsional) untuk wake berbasis gerakan.
- Board final: ESP32-S3 DevKit (sesuai format.md) atau Raspberry Pi/XIAO (proposal v2)?
- Anggaran: v2 melebihi Rp400.000; perlu pangkas komponen.
- Dua proposal paralel (proposal.md dan proposal_v2.md): pilih satu atau gabungkan.

## Status proposal

> Rencana perbaikan: lihat `notes/TODO.md` dan `notes/PLAN.md`.

- `drafts/proposal.md` / `final/proposal.md`: proposal pertama (ESP32-S3 DevKit, R307/AS608, OV2640).
- `drafts/proposal_v2.md`: proposal kedua (Raspberry Pi/XIAO, R503, passive liveness).
- Lihat `notes/TODO.md` untuk daftar perbaikan agar v2 sesuai `format.md`.