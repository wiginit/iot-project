# PLAN — Cara Memperbaiki proposal_v2.md dan rab_v2.md

> **PENTING:** `format.md` adalah panduan (guide). JANGAN ubah, edit, atau hapus isi `format.md`. File ini hanya dibaca sebagai referensi syarat minimum, luaran, batasan komponen, dan penilaian.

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

## 5. Alternatif hardware (opsional, jika tetap ingin Pi/XIAO atau hemat biaya)

Bagian ini memberi pilihan komponen. Pilih satu kombinasi lalu catat di proposal dan RAB. Harga perkiraan per unit (Rp, Indonesia).

### 5.1 Board (pilih satu)

| Opsi | Board | Harga (Rp) | Pros | Cons |
| --- | --- | --- | --- | --- |
| A | ESP32-S3 DevKit (lab) | 0 | Sesuai format.md, murah, hemat daya | Memori/CPU terbatas untuk ML |
| B | Seeed XIAO ESP32-S3 Sense | ~254.000 | Kecil, ada kamera onboard, hemat daya | Pin terbatas, ML wajib di server |
| C | Raspberry Pi 4 (aset kampus) | 0 (board) | Banyak pin, OS Linux, WiFi 2.4/5 GHz + Ethernet | Butuh aksesori (adaptor, SD, pendingin), konsumsi daya tinggi |
| D | Raspberry Pi 5 (aset kampus) | 0 (board) | Lebih cepat, RTC onboard | Adaptor 27W, kabel CSI 22-pin khusus, konsumsi daya tinggi |
| E | Raspberry Pi Zero 2 W (aset kampus) | 0 (board) | Sangat murah/kecil | Hanya ambil gambar, ML wajib di server, WiFi 2.4 GHz |

**Rekomendasi:** Opsi A (ESP32-S3 DevKit) untuk memenuhi format.md dan anggaran.

### 5.2 Sensor sidik jari (pilih satu)

| Opsi | Sensor | Harga (Rp) | Pros | Cons |
| --- | --- | --- | --- | --- |
| A | R307/AS608 | ~150.000 | Murah, mudah dibeli, cukup untuk demo | Kapasitas 100–1000 template, rentan spoofing |
| B | R503 | ~396.000 | Kapasitif, Ring LED RGB, 200 slot, tampilan lebih baik | Lebih mahal, varian harus tepat (3,3V, M25, 200 slot) |
| C | GT-521F32 / GT-521F52 | ~200.000–400.000 | Kapasitas lebih besar | Lebih sulit dicari di toko lokal |
| D | Tanpa sidik jari (face-only) | 0 | Lebih murah, kontakless | Risiko spoofing tinggi tanpa liveness, butuh ML |

**Rekomendasi:** Opsi A (R307/AS608) untuk hemat biaya; Opsi B (R503) jika butuh tampilan LED dan kapasitas 200.

### 5.3 Kamera (pilih satu, opsional)

| Opsi | Kamera | Harga (Rp) | Pros | Cons |
| --- | --- | --- | --- | --- |
| A | OV2640 (modul) | ~120.000 | Murah, cukup untuk verifikasi wajah | Resolusi rendah, tergantung pencahayaan |
| B | OV5640 (autofocus) | ~200.000–400.000 | Lebih tajam, autofocus | Lebih mahal, butuh driver yang sesuai |
| C | Pi Camera Module 3 / IMX219 | ~225.000–450.000 | Autofocus, kualitas baik | Khusus Raspberry Pi, kabel CSI khusus |
| D | Webcam USB UVC 1080p | ~150.000 | Plug-and-play, tahan banting kabel | Lebih besar, konsumsi USB |
| E | Tanpa kamera (fingerprint-only) | 0 | Paling murah dan hemat daya | Tidak ada bukti visual, rentan buddy punching |

**Rekomendasi:** Opsi A (OV2640) untuk MVP; Opsi E jika anggaran sangat mepet.

### 5.4 Display (pilih satu, opsional)

| Opsi | Display | Harga (Rp) | Pros | Cons |
| --- | --- | --- | --- | --- |
| A | OLED 0.96" SSD1306 (I2C) | ~25.000–40.000 | Sangat murah, I2C sederhana | Kecil, kurang terbaca dari jauh |
| B | OLED 2.42" SSD1309 (SPI/I2C) | ~234.000 | Terbaca dari jauh, SPI cepat | Lebih mahal, butuh pin lebih banyak |
| C | LCD 16x2 (I2C) | ~20.000–35.000 | Murah, mudah dipakai | Tampilan teks saja, kurang menarik |
| D | TFT LCD 2.8" ILI9341 | ~80.000–150.000 | Warna, resolusi lebih tinggi | Butuh lebih banyak pin dan memori |
| E | Tanpa display (LED + buzzer saja) | 0 | Paling hemat biaya dan daya | UX kurang, sulit debug |

**Rekomendasi:** Opsi A (OLED 0.96") untuk hemat biaya; Opsi B jika butuh terbaca dari jauh.

### 5.5 Kombinasi yang disarankan (board + sensor + kamera + display)

| Kombinasi | Board | Sidik Jari | Kamera | Display | Estimasi Biaya (Rp) | Catatan |
| --- | --- | --- | --- | --- | --- | --- |
| 1 (format.md, paling aman) | ESP32-S3 DevKit (lab) | R307/AS608 | OV2640 | OLED 0.96" | ~295.000 | Sesuai format.md, di bawah Rp400.000 |
| 2 (hemat) | ESP32-S3 DevKit (lab) | R307/AS608 | Tanpa kamera | LED + buzzer | ~160.000 | Paling murah, cocok MVP |
| 3 (nilai plus) | ESP32-S3 DevKit (lab) | R503 | OV2640 | OLED 2.42" | ~560.000 | Melebihi Rp400.000, butuh persetujuan |
| 4 (Pi, mahal) | Raspberry Pi 4 (aset) | R503 | Pi Camera Module 3 | OLED 2.42" | ~1.800.000+ | Melebihi batas, hanya jika dosen izin |
| 5 (XIAO, menengah) | XIAO ESP32-S3 Sense | R307/AS608 | OV2640 (eksternal) | OLED 0.96" | ~430.000 | Sedikit di atas Rp400.000 |

**Rekomendasi akhir:** Kombinasi 1 untuk memenuhi `format.md` dan anggaran. Kombinasi 2 jika anggaran sangat mepet.

### 5.6 Catatan pemilihan

- Board ESP32-S3 DevKit dari lab = Rp0, sehingga hemat anggaran untuk komponen lain.
- Kamera dan display adalah opsional (nilai plus); sistem minimum hanya butuh 2 sensor berbeda + 1 aktuator.
- Jika pakai Pi/XIAO, simpan di lampiran "Alternatif Platform" dan minta persetujuan dosen karena melebihi Rp400.000.
- Sensor dari kit lab (DHT22, LDR) gratis dan memenuhi "minimal dua sensor dengan besaran berbeda".
- Aktuator dari kit lab (LED, servo) gratis; buzzer murah sebagai cadangan.

**Kesimpulan:** untuk tugas ini, pakai Kombinasi 1 atau 2. Hindari Pi/XIAO kecuali dosen menyetujui.

## 6. Opsi 1 gedung (hemat biaya)

`rab_v2.md` saat ini dihitung untuk **2 gedung** (lobby A & B), masing-masing 1 perangkat. Jika hanya 1 gedung, biaya turun signifikan.

### Perbandingan biaya: 2 gedung vs 1 gedung (Kombinasi 1)

| Komponen | Qty 2 Gedung | Subtotal 2 Gedung (Rp) | Qty 1 Gedung | Subtotal 1 Gedung (Rp) |
| --- | --- | --- | --- | --- |
| Sensor fingerprint R307/AS608 | 2 | 300.000 | 1 | 150.000 |
| Modul kamera OV2640 | 2 | 240.000 | 1 | 120.000 |
| OLED 0.96" SSD1306 | 2 | 70.000 | 1 | 35.000 |
| Buzzer | 2 | 20.000 | 1 | 10.000 |
| PIR sensor (opsional) | 2 | 40.000 | 1 | 20.000 |
| Modul charger TP4056 + baterai (opsional) | 2 | 60.000 | 1 | 30.000 |
| Casing, terminal block, baut | 2 | 100.000 | 1 | 50.000 |
| Kabel, protoboard, standoff (bersama) | 2 paket | 30.000 | 1 paket | 15.000 |
| **Total (dengan kamera + baterai + casing)** |  | **~460.000** |  | **~240.000** |
| **Total (tanpa kamera/baterai, MVP)** |  | **~210.000** |  | **~120.000** |

### Catatan

- Komponen dari kit lab (ESP32-S3, breadboard, jumper, resistor, DHT22/LDR, LED, push button, servo) = Rp0.
- Penurunan biaya ~40–50% karena qty perangkat dibagi dua.
- Komponen bersama (kabel, protoboard, standoff, driver buzzer) dikurangi qty-nya.
- Cocok untuk MVP/demo di satu lokasi (1 lobby atau 1 ruang lab).

**Tindakan di rab_v2.md:** ubah "Qty (2 Gedung)" menjadi "Qty (1 Gedung)", sesuaikan subtotal dan total, tulis "Jumlah Lokasi: 1 Gedung", dan hapus baris gedung kedua.

### 6.1 Hapus item cadangan (spare) untuk potong biaya

Item "cadangan" (spare) tidak wajib untuk demo/MVP. Menghapusnya bisa potong biaya.

### Item cadangan di rab_v2.md yang bisa dihapus

| Baris | Item Cadangan | Harga (Rp) | Alasan hapus |
| --- | --- | --- | --- |
| 11 (BOM Bersama) | Cadangan Sensor R503 | 396.005 | Tidak wajib; beli hanya jika sensor rusak |
| 5 (BOM Pi) | (tidak ada cadangan eksplisit) | - | - |
| 5 (BOM XIAO) | Cadangan XIAO ESP32-S3 Sense | 254.000 | Tidak wajib; beli hanya jika board rusak |
| 6 (BOM XIAO) | Modul Kamera OV5640 Autofocus | 407.000 | Opsional; pakai kamera bawaan dulu |
| 4 (BOM XIAO) | Paket Resistor & Kapasitor (RC Reset) | 0 | Opsional; hanya jika pakai Opsi 1 I2C |
| 12 (BOM Pi) | Modul RTC DS3231 (I2C) | 40.000 | Opsional; hanya jika mode offline penuh |
| 13 (BOM Pi) | Baterai RTC 2-pin JST | 131.000 | Opsional; hanya jika mode offline penuh |
| 11 (BOM Pi) | Webcam USB UVC 1080p | 300.000 | Opsional; alternatif jika kabel flex bermasalah |
| 10 (BOM Bersama) | Lampu LED Putih Penerang Wajah 5V | 0 | Opsional; hanya jika pencahayaan kurang |
| 14 (BOM Pi) | Adaptor micro-USB & Kabel mini-CSI (Pi Zero 2 W) | 0 | Opsional; hanya jika unit Pi Zero 2 W |

### Estimasi penghematan jika hapus semua cadangan/opsional

| Skenario | Total sebelum (Rp) | Total sesudah (Rp) | Hemat (Rp) |
| --- | --- | --- | --- |
| Kombinasi 1, 2 gedung, dengan cadangan | ~460.000 | ~460.000 | 0 |
| Kombinasi 1, 2 gedung, tanpa cadangan | ~460.000 | ~60.000 (hanya wajib) | ~400.000 |
| Kombinasi 1, 1 gedung, tanpa cadangan | ~240.000 | ~120.000 | ~120.000 |

**Catatan:** item cadangan tidak wajib untuk demo. Beli hanya jika dana tersisa atau ada risiko kerusakan. Untuk anggaran ketat, hapus semua item cadangan dan opsional.

**Tindakan di rab_v2.md:** hapus baris item cadangan/opsional, atau tandai sebagai "Opsional (bisa dihapus)". Sesuaikan subtotal dan total.

## 7. Keamanan dan ketahanan (wajib tambahkan)

- TLS untuk MQTT, HTTPS untuk HTTP.
- Sandi/token di NVS, tidak hardcode.
- Reconnect otomatis WiFi/server.
- Jika sensor gagal dibaca, kirim status error dan tidak berhenti.
- Buffer offline di SPIFFS.

## 8. Hemat daya (wajib tambahkan)

- State: deep sleep (default), light sleep, active.
- Wake: tombol/PIR/timer RTC.
- Sleep: setelah check-in + grace period, atau tidak ada gerakan N menit, atau baterai rendah.
- Power-gate kamera/sensor/backlight.
- Perkiraan beban aktif ~400–500 mA puncak.
- Catatan: pass-by face (kamera selalu on) bertentangan dengan deep sleep → gunakan wake via PIR + jendela aktif singkat.

## 9. Urutan eksekusi

1. Putuskan board final (ESP32-S3).
2. Tulis ulang `proposal_v2.md` dengan bagian 3 di atas.
3. Pangkas `rab_v2.md` dengan bagian 4.
4. Perbarui `notes/wiring.md` — pertahankan pin ESP32-S3, pindahkan pin Pi/XIAO ke lampiran (sudah dilakukan).
5. Perbarui `notes/kelompok.md` — sesuaikan pembagian peran dengan jumlah anggota (sudah ditambah catatan).
6. Perbarui `notes/biometrik-tunggal.md` — tambahkan pendekatan v2 (sudah dilakukan).
7. Perbarui `outline.md` — sudah dilakukan.
8. Simpan checkpoint baru, lalu push jika diminta.

## 10. Checklist sebelum submit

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