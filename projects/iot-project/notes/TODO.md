# TO DO FIX PROPOSAL_V2 / RAB_V2

> **PENTING:** `format.md` adalah panduan. JANGAN edit `format.md`.

> **BACKUP:** Folder `drafts/copy/` berisi salinan asli file v2. JANGAN ubah folder ini sampai pengguna memintanya.

> Lihat `notes/PLAN.md` untuk rencana langkah demi langkah (instruksi detail, alternatif hardware, dan checklist).

> **STATUS TERKINI (v2 Draft 1.3):** `drafts/proposal_v2.md`, `drafts/rab_v2.md`, `notes/wiring.md`, dan `notes/Guide_v2.md` sudah diperbarui memakai **ESP32-S3 DevKit (lab)** sebagai board utama + **ESP32-CAM OV2640** sebagai modul kamera UART (1 gedung, mode offline sidik jari saja, total wajib Rp339.700 termasuk ongkir). **PIR** tidak diperlukan (tombol fisik sudah cukup untuk wake dan memakai adaptor 5V 2A) dan **Lampu LED Putih 5V** tidak diperlukan (sudah ada Flash LED onboard ESP32-CAM pada `GPIO 4`). Daftar di bawah adalah catatan audit awal sebelum perbaikan tersebut.

> **OFFLINE MODE:** Lihat `notes/Guide_v2.md` untuk catatan mode offline sidik jari saja, peran SD card, penyimpanan template AS608, antrean pending, dan keputusan yang masih terbuka.

## Tujuan

Buat `drafts/proposal_v2.md` dan `drafts/rab_v2.md` sesuai dengan `format.md` (syarat minimum, luaran proposal, batasan komponen, dan penilaian). Saat ini v2 belum memenuhi beberapa syarat wajib.

## A. Masalah utama (harus diperbaiki)

1. **Papan (board)** — `format.md` Tabel 1 mewajibkan "ESP32-S3 DevKit dari lab". v2 memakai Raspberry Pi 4/5 atau XIAO ESP32-S3 Sense. Pilih salah satu:
   - Opsi 1: ganti board menjadi ESP32-S3 DevKit (sesuai format.md), atau
   - Opsi 2: tulis justifikasi dan minta persetujuan dosen (risiko ditolak).
2. **Anggaran (budget)** — batas komponen baru maksimal Rp400.000 per kelompok (sudah termasuk ongkir dan casing). v2 total ~Rp3,6M (Pi) / ~Rp3,7M (XIAO). Harus dipangkas atau ganti ke komponen murah (ESP32-S3, R307/AS608, OV2640, buzzer, LED, casing) agar di bawah Rp400.000.
3. **Komponen dari lab** — format.md menyediakan ESP32-S3 DevKit, breadboard, jumper, resistor, DHT11/22, LDR, push button, LED, servo SG90. v2 tidak memakai komponen lab. Tambahkan pemakaian minimal 2 sensor berbeda dari kit lab (misalnya DHT22 + LDR) agar memenuhi "minimal dua sensor dengan besaran berbeda".
4. **Aktuator jarak jauh** — format.md mewajibkan minimal satu aktuator yang bisa dikendalikan dari jarak jauh. v2 hanya punya buzzer (lokal). Tambahkan aktuator yang bisa dikontrol dari dashboard (misalnya LED, relay, atau servo dari kit lab).

## B. Bagian proposal yang hilang (format.md D.1)

Tambahkan ke `proposal_v2.md` bagian-bagian berikut:

5. **Masalah yang ingin diselesaikan** — tulis konteks dan masalah utama (lupa absen, titip absen, rekap manual) + siapa yang terdampak (dosen, petugas, admin, manajemen). Lihat `notes/masalah.md`.
6. **Kebutuhan sistem** — data yang dipantau, yang dikendalikan, frekuensi data (event-based + heartbeat tiap 60 detik), mode hemat daya.
7. **Diagram arsitektur** — buat diagram Mermaid/PlantUML dari perangkat sampai dashboard, termasuk broker/server. v2 saat ini hanya deskripsi teks.
8. **Skema rangkaian** — nomor pin ESP32-S3 (jika pakai ESP32-S3) yang dipakai, dengan catatan finalisasi di Fritzing.
9. **Rancangan data** — contoh payload JSON, daftar topik MQTT dan endpoint HTTP beserta arah data (publish/subscribe, POST/GET).
10. **Rancangan keamanan** — cara login broker/server, penyimpanan sandi/token di NVS, siapa yang boleh mengirim perintah, liveness (MVP tanpa liveness → challenge-response → ML server).
11. **Daftar komponen final dengan harga** — masukkan tabel komponen + harga ke proposal (bukan hanya di `rab_v2.md`), dengan total di bawah Rp400.000.
12. **Pembagian peran** — tulis pembagian peran (format.md Tabel 2: perangkat, komunikasi & keamanan, server & dashboard) atau sesuaikan dengan 3 orang per kelompok (format.md menyebut "Kelompok 3 orang per kelompok").

## C. Syarat minimum Tabel 1 yang belum tercakup

13. **Hemat daya** — tambahkan bagian manajemen daya: state (deep sleep / light sleep / active), wake source, sleep condition, power-gate periferal, perkiraan beban arus (~mA), dan perkiraan umur baterai.
14. **Ketahanan** — tambahkan reconnect otomatis WiFi/server, buffer offline di SPIFFS, kirim status error jika sensor gagal dibaca.
15. **Keamanan (aturan wajib)** — pastikan tidak memakai broker publik tanpa akun, tidak memakai `setInsecure()`/`curl -k`, tidak hardcode sandi/token, tidak memakai cloud berbayar. Tambahkan pernyataan eksplisit.
16. **Komunikasi** — pastikan menyebut WiFi + HTTP/MQTT + JSON, plus TLS (MQTT) / HTTPS (HTTP) sesuai format.md.

## D. Penyesuaian RAB v2 (`rab_v2.md`)

17. Pangkas total anggaran agar di bawah Rp400.000 (termasuk ongkir dan casing).
18. Ganti komponen mahal (Raspberry Pi aksesori, kamera CSI, microSD High Endurance, adaptor 27W) dengan komponen kit lab + komponen murah.
19. Tambahkan kolom/link toko untuk setiap komponen baru (sudah ada, tapi pastikan semua baris terisi).
20. Sesuaikan daftar komponen dengan proposal final (board, sensor, aktuator).

## E. Hal yang sudah baik di v2 (pertahankan)

- Aktor dan aturan bisnis (bebas gedung, anti-dobel 4 menit, timeout 15 detik, target <30 detik).
- Alur normal dan fallback (sidik jari gagal 3x → face-only).
- Passive liveness.
- Sinkronisasi template R503 antar gedung.
- Struktur data dasar (tabel dosen, biometrik, gedung, perangkat, log_absensi, admin_users).
- Tahapan kerja dan daftar pengujian.
- Daftar risiko & mitigasi.
- Perbandingan platform (Pi vs XIAO) — bisa dipertahankan sebagai analisis, tapi final harus pilih satu board yang sesuai format.md.

## F. Urutan kerja yang disarankan

1. Putuskan board final (ESP32-S3 DevKit agar sesuai format.md).
2. Tulis ulang `proposal_v2.md` dengan semua bagian di bagian B dan C.
3. Sesuaikan `rab_v2.md` dengan board dan komponen final (bagian D).
4. Perbarui `notes/wiring.md` dengan pin ESP32-S3 (sudah ada) dan hapus/arsipkan pin Pi/XIAO jika tidak dipakai.
5. Perbarui `notes/kelompok.md` dengan pembagian peran sesuai jumlah anggota kelompok.
6. Simpan checkpoint baru.