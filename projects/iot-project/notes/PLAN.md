# PLAN — Cara Memperbaiki proposal_v2.md dan rab_v2.md

> **BACKUP:** Folder `drafts/copy/` berisi salinan asli file v2 (proposal_v2.md, rab_v2.md). Folder ini adalah cadangan. JANGAN ubah, pindah, atau hapus isi `drafts/copy/` sampai pengguna memintanya. Gunakan folder ini sebagai referensi jika perlu membandingkan perubahan.

Panduan langkah demi langkah untuk memenuhi `notes/TODO.md` dan `format.md`. Ikuti urutan di bagian F (urutan kerja).

## 1. Putuskan board final

**Rekomendasi:** pakai ESP32-S3 DevKit (dari lab) agar sesuai `format.md` Tabel 1 ("Papan: ESP32-S3 DevKit dari lab") dan batas anggaran Rp400.000.

- Jika pakai ESP32-S3: hapus/arsipkan bagian Raspberry Pi dan XIAO dari proposal v2, atau pindahkan ke lampiran "alternatif".
- Jika tetap pakai Pi/XIAO: minta persetujuan dosen tertulis, dan ganti board di `format.md` (tidak disarankan).

**Tindakan:** pilih ESP32-S3 DevKit. Semua pin mapping memakai `notes/wiring.md` (bagian ESP32-S3 yang sudah ada).

## 2. Sensor dan aktuator (minimum 2 sensor + 1 aktuator)

- Sensor 1: sidik jari (R307/AS608 atau R503) — komponen baru.
- Sensor 2: dari kit lab (DHT22 suhu/kelembapan ATAU LDR cahaya) — gratis.
- Aktuator: buzzer + LED dari kit lab (gratis); opsional relay (jika ada pintu otomatis).
- Jika tetap pakai kamera: OV2640 (komponen baru, ~Rp120.000) sebagai sensor wajah.

**Alternatif hemat:** jika anggaran mepet, pakai hanya sidik jari + DHT22/LDR (tanpa kamera) untuk MVP, lalu tambah kamera sebagai nilai plus.

## 3. Struktur proposal_v2.md (tambahkan bagian yang hilang)

Tambahkan bagian berikut, dengan urutan seperti `final/proposal.md`:

1. **1. Masalah yang ingin diselesaikan** — salin/adaptasi dari `notes/masalah.md` dan `final/proposal.md` section 1.
2. **2. Kebutuhan sistem** — data yang dipantau, yang dikendalikan, frekuensi (event + heartbeat 60 detik), mode hemat daya. Salin dari `final/proposal.md` section 2 dan 2b.
3. **3. Arsitektur sistem** — edge/fog/cloud + diagram Mermaid (salin dari `final/proposal.md` section 3). Tambahkan alur data check-in.
4. **4. Skema rangkaian** — pin ESP32-S3 dari `notes/wiring.md` (bagian ESP32-S3). Tambahkan catatan finalisasi di Fritzing.
5. **5. Rancangan data** — contoh payload JSON, topik MQTT (`absensi/data`, `absensi/cmd`), endpoint HTTP (`POST /api/attendance`, `GET /api/users`).
6. **6. Rancangan keamanan** — TLS+login (MQTT), HTTPS+token (HTTP), sandi/token di NVS, hanya admin mendaftar biometrik, liveness (MVP → challenge-response → ML server).
7. **7. Daftar komponen final** — tabel komponen + harga, total < Rp400.000. Lihat bagian 4 di bawah.
8. **8. Pembagian peran** — sesuaikan dengan jumlah anggota kelompok (format.md: 3 orang per kelompok) atau pertahankan 6 orang jika kelompok memang 6. Tulis peran: perangkat, komunikasi & keamanan, server & dashboard.
9. **9. Rencana kerja** — salin dari `final/proposal.md` section 9.
10. **10. Manajemen daya** — salin dari `final/proposal.md` section 10 (state, wake, sleep, power-gate, perkiraan beban).
11. **11. Hysteresis & PIR** — salin dari `final/proposal.md` section 11.
12. **12. Referensi** — tautan ke `notes/`.

**Bagian yang bisa dipertahankan dari v2:** aktor & aturan bisnis, alur normal/fallback, passive liveness, sinkronisasi template, struktur data, tahapan kerja, risiko, perbandingan platform (pindah ke lampiran).

## 4. Anggaran (rab_v2.md) — target < Rp400.000

Contoh anggaran minimal (komponen baru saja):

| Komponen | Sumber | Harga (Rp) |
| --- | --- | --- |
| ESP32-S3 DevKit + kabel USB-C | Lab | 0 |
| Breadboard, jumper, resistor | Lab | 0 |
| Push button, LED | Lab | 0 |
| Sensor fingerprint R307/AS608 | Baru | ~150.000 |
| Modul kamera OV2640 (opsional) | Baru | ~120.000 |
| Buzzer | Baru/Lab | ~10.000 |
| LCD/OLED (opsional) | Baru | ~50.000 |
| PIR sensor (opsional) | Baru | ~20.000 |
| Modul charger TP4056 + baterai Li-ion (opsional) | Baru | ~30.000 |
| Casing, terminal block, baut | Baru | ~50.000 |
| **Total (tanpa opsi baterai/kamera)** |  | **~210.000** |
| **Total (dengan kamera + baterai)** |  | **~380.000** |

**Tindakan:** pangkas rab_v2.md agar total < Rp400.000. Hapus baris Raspberry Pi/XIAO aksesori (adaptor 27W, Active Cooler, microSD High Endurance, kabel CSI). Ganti dengan komponen kit lab + komponen murah. Pastikan setiap komponen baru punya link toko.

## 5. Alternatif hardware (jika tetap ingin Pi/XIAO)

Jika dosen mengizinkan board non-ESP32-S3:
- Simpan bagian Pi/XIAO di lampiran "Alternatif Platform".
- Tetap sediakan jalur ESP32-S3 sebagai utama (sesuai format.md).
- Anggaran Pi/XIAO tetap melebihi Rp400.000 → minta persetujuan dosen dan jelaskan bahwa board adalah aset kampus (Rp0), tetapi aksesori tetap mahal.

**Rekomendasi:** jangan pakai Pi/XIAO untuk tugas ini; terlalu mahal dan tidak sesuai format.md.

## 6. Keamanan dan ketahanan (wajib tambahkan)

- TLS untuk MQTT, HTTPS untuk HTTP.
- Sandi/token di NVS, tidak hardcode.
- Reconnect otomatis WiFi/server.
- Jika sensor gagal dibaca, kirim status error dan tidak berhenti.
- Buffer offline di SPIFFS.

## 7. Hemat daya (wajib tambahkan)

- State: deep sleep (default), light sleep, active.
- Wake: tombol/PIR/timer RTC.
- Sleep: setelah check-in + grace period, atau tidak ada gerakan N menit, atau baterai rendah.
- Power-gate kamera/sensor/backlight.
- Perkiraan beban aktif ~400–500 mA puncak.
- Catatan: pass-by face (kamera selalu on) bertentangan dengan deep sleep → gunakan wake via PIR + jendela aktif singkat.

## 8. Urutan eksekusi

1. Putuskan board final (ESP32-S3).
2. Tulis ulang `proposal_v2.md` dengan bagian 3 di atas.
3. Pangkas `rab_v2.md` dengan bagian 4.
4. Perbarui `notes/wiring.md` — pertahankan pin ESP32-S3, pindahkan pin Pi/XIAO ke lampiran (sudah dilakukan).
5. Perbarui `notes/kelompok.md` — sesuaikan pembagian peran dengan jumlah anggota (sudah ditambah catatan).
6. Perbarui `notes/biometrik-tunggal.md` — tambahkan pendekatan v2 (sudah dilakukan).
7. Perbarui `outline.md` — sudah dilakukan.
8. Simpan checkpoint baru, lalu push jika diminta.

## 9. Checklist sebelum submit

- [ ] Board = ESP32-S3 DevKit (sesuai format.md).
- [ ] Total anggaran < Rp400.000.
- [ ] Minimal 2 sensor berbeda (1 dari kit lab).
- [ ] Minimal 1 aktuator yang bisa dikontrol dari jarak jauh.
- [ ] Ada otomasi/notifikasi.
- [ ] Ada diagram arsitektur.
- [ ] Ada skema rangkaian dengan nomor pin.
- [ ] Ada payload JSON + topik MQTT + endpoint HTTP.
- [ ] Ada rancangan keamanan.
- [ ] Ada manajemen daya + pengukuran arus.
- [ ] Ada ketahanan (reconnect, buffer offline, status error).
- [ ] Ada pembagian peran + rencana kerja.
- [ ] Casing disebutkan.
- [ ] Tidak ada broker publik, `setInsecure()`, hardcode secrets, cloud berbayar.