# Proposal Rancangan Sistem Absensi Dosen (IoT + Face Recognition)

Versi: Draft 1.3
Tanggal: Desember 2026
Status: Rancangan Teknis Dasar — ESP32-S3 DevKit + ESP32-CAM OV2640 (1 gedung)
Daftar Komponen & Anggaran (Terpisah): BOM & RAB - Sistem Absensi Dosen IoT

## 1. Ringkasan Proyek & Ruang Lingkup

Sistem ini dirancang untuk absensi dosen di 1 gedung kampus (area lobby Gedung A), menggunakan 1 perangkat yang melayani absen masuk dan keluar sekaligus, dengan perkiraan jumlah sekitar 50 dosen. Verifikasi utama memakai sidik jari (sensor R307/AS608) yang dilanjutkan verifikasi wajah memakai kamera OV2640 serta passive liveness di server lokal. Absensi mencatat kehadiran per kedatangan ke kampus (jam datang dan jam pulang), bukan per jadwal mata kuliah.

Konfigurasi hardware final memakai **ESP32-S3 DevKit (dari lab)** sebagai pengendali utama dan paket **ESP32-CAM OV2640 + shield downloader ESP32-CAM-MB** sebagai modul kamera khusus via UART:

- Board utama: ESP32-S3 DevKit dari lab (sesuai format).
- Modul kamera UART: ESP32-CAM (OV2640 onboard) + shield downloader ESP32-CAM-MB (CH340); WiFi pada ESP32-CAM dimatikan dan hanya bertugas mengambil foto JPEG lalu mengirimkannya ke ESP32-S3 lewat 4 kabel (`5V`, `GND`, `TX`, `RX`).
- Sensor sidik jari: R307/AS608 terhubung langsung ke ESP32-S3.
- Display: OLED 0.96" SSD1306 (I2C) terhubung langsung ke ESP32-S3.
- Input & aktuator: 2 tombol fisik (MASUK/KELUAR) dan LED indikator dari lab (dapat dikontrol dari dashboard) terhubung langsung ke GPIO ESP32-S3 (tanpa perlu PCF8574). Flash LED onboard ESP32-CAM dapat dipakai sebagai penerang tambahan.
- Casing dan perlengkapan rakit untuk 1 perangkat.

Termasuk dalam tahap ini:

- 1 perangkat titik absen (ESP32-S3 DevKit, ESP32-CAM OV2640 + shield downloader ESP32-CAM-MB sebagai modul kamera UART, sensor sidik jari R307/AS608, layar OLED 0.96", 2 tombol fisik, dan LED).
- Catu daya utama dari adaptor USB 5V 2A ke stopkontak (mencatu ESP32-S3 dan ESP32-CAM secara paralel dengan `GND` bersama).
- Opsi baterai alternatif (tidak wajib): paket TP4056 berproteksi + baterai Li-ion + holder + sakelar untuk daya portabel saat demo.
- Mode offline terbatas: sidik jari dicocokkan di sensor AS608, lalu ESP32-S3 menyimpan absensi pending di flash internal (LittleFS). Event offline tidak memiliki foto wajah; setelah online, server menandainya untuk ditinjau admin.
- Server lokal kampus (sementara dapat dijalankan di laptop) untuk REST API, database, serta pemrosesan face recognition dan passive liveness.
- Dashboard admin (web dashboard atau aplikasi mobile/APK, ditentukan pada tahap implementasi).

Ditunda ke tahap pengembangan lanjutan:

- Mode offline lanjutan dengan bukti foto wajah di SD card dan RTC untuk menjaga waktu saat listrik padam.
- UPS/cadangan otomatis saat listrik padam (di luar opsi baterai portabel).
- Desain casing final (dibuat di Blender setelah dimensi komponen final diukur langsung).
- Lampu penerang wajah tambahan (tahap awal mengandalkan penyesuaian posisi pemasangan di lobby dan flash LED onboard).
- Sinkronisasi jadwal dengan SIAKAD kampus dan aturan jam kerja/keterlambatan.

## 2. Aktor & Aturan Bisnis

### Aktor

| Aktor | Peran |
| --- | --- |
| Dosen | Melakukan absen masuk dan keluar di Gedung A |
| Admin (Akademik/BAAK/Kepegawaian) | Mengelola data dosen, pendaftaran biometrik, hak akses, koreksi manual, dan ekspor laporan |
| Perangkat Gedung A | Membaca input tombol, sidik jari, dan foto/frame wajah, menyimpan antrean absensi sementara di LittleFS saat offline, serta menampilkan status di OLED |
| Server Lokal Kampus | Menangani API, pencocokan wajah, passive liveness, penyimpanan database, dan penyajian data dashboard |

### Aturan operasional yang disepakati

- Lokasi absen: Dosen melakukan absen masuk dan keluar di Lobby Gedung A.
- Jam hadir: Belum ada aturan jam kerja atau status telat pada tahap ini; sistem hanya mencatat waktu hadir dan pulang.
- Lupa absen keluar: Kolom absen keluar dibiarkan kosong.
- Izin, sakit, dan cuti: Konfirmasi tetap manual melalui chat ke admin akademik, lalu dicatat/diubah oleh admin melalui fitur edit manual di dashboard.
- Dosen tamu: Tidak termasuk dalam cakupan sistem.
- Dosen tidak aktif / resign: Admin dapat menghapus data dosen secara manual. Jika belum dihapus, sistem menampilkan notifikasi peringatan setelah dosen tidak aktif selama 2 bulan dengan opsi tindak lanjut (tetap simpan, nonaktifkan, atau hapus). Apabila notifikasi tetap diabaikan, data opsional dapat dihapus otomatis 3 bulan setelah notifikasi tersebut.
- Pencegahan scan ganda (anti-dobel): Scan ulang oleh dosen yang sama dalam rentang 4 menit diabaikan dan layar menampilkan keterangan bahwa absensi sudah tercatat.
- Mode offline (sidik jari saja): Jika WiFi atau server tidak tersedia, perangkat tetap menerima absensi dari sidik jari yang cocok di AS608. Event disimpan sebagai `pending` di LittleFS internal tanpa foto wajah, dan OLED menampilkan "Tersimpan offline". Saat online, event diunggah dan ditampilkan di dashboard untuk ditinjau admin.
- Pendaftaran biometrik dan perubahan data dosen hanya dilakukan saat online. Antrean offline memakai `event_id` unik; server menolak duplikat dan perangkat menghapus event setelah menerima konfirmasi.
- Timeout pemilihan awal: Jika tidak ada lanjutan scan dalam 15 detik setelah tombol ditekan, perangkat kembali ke layar siaga (standar praktis antrean).
- Target waktu proses: Kurang dari 30 detik per siklus absen.
- Laporan harian: Jam datang diambil dari scan MASUK pertama, jam pulang dari scan KELUAR terakhir. Jika terdapat KELUAR tanpa MASUK pada hari yang sama, data tetap dicatat dengan penanda agar diperiksa admin.
- Keamanan dan privasi: Telah dikoordinasikan dengan pihak kampus untuk kebutuhan proyek ini. Pemrosesan dan penyimpanan dilakukan di jaringan lokal kampus. Sebagai praktik baik, data wajah utama disimpan dalam bentuk vektor embedding (foto audit untuk mode fallback wajah-saja disarankan disimpan sementara maksimal 30 hari). Kata sandi default sensor sidik jari (0x00000000) digunakan selama prototipe dengan opsi penguncian pada tahap produksi.

## 3. Alur Teknis Sistem

### 3.1 Alur Absensi Normal (Online: Sidik Jari + Wajah)

1. Dosen menekan tombol fisik **MASUK** atau **KELUAR** (sistem menyimpan tipe absen untuk sesi aktif; jika tidak ada scan dalam 15 detik, layar kembali siaga).
2. Layar OLED meminta dosen menempelkan jari pada sensor **R307/AS608**.
3. Sensor mencocokkan sidik jari secara lokal di dalam modul dan mengembalikan `slot_id` ke **ESP32-S3**.
4. **ESP32-S3** mengirim perintah `CAPTURE` lewat UART ke **ESP32-CAM**; ESP32-CAM mengaktifkan kamera OV2640, mengambil frame wajah JPEG, dan mengirimkannya kembali ke ESP32-S3.
5. **ESP32-S3** mengirim frame wajah, `id_dosen`, `id_perangkat`, dan tipe absen ke server lokal kampus melalui WiFi (HTTPS/HTTP dengan token).
6. Server lokal menjalankan **passive liveness** lalu **verifikasi wajah 1:1** terhadap `id_dosen` tersebut.
7. Jika lolos (dan tidak terkena aturan anti-dobel 4 menit), data absensi dicatat ke database, OLED menampilkan nama dosen serta waktu absen, dan LED memberi konfirmasi.

### 3.2 Subsistem Sidik Jari (AS608 & Penyimpanan Template)

Sensor sidik jari **R307/AS608** berfungsi sebagai verifikasi utama yang terhubung ke ESP32-S3 melalui UART2 (`GPIO 17/18`):

- **Penyimpanan & Kapasitas Template:** Template sidik jari disimpan langsung di memori internal modul R307/AS608 (tidak di LittleFS maupun SD card). Varian umum AS608 memiliki kapasitas **162–300 slot** (R307 hingga 1.000 slot); pengadaan wajib memilih varian **minimal 200 slot** agar cukup untuk ±50 dosen × 2 jari (sekitar 100 slot).
- **Pendaftaran (Enrollment) & Pencocokan:** Pendaftaran dilakukan saat online dengan 3x pemindaian per jari. Saat absensi, ESP32-S3 hanya mengirim perintah pencarian dan menerima nomor `slot_id` hasil pencocokan 1:N di dalam sensor (< 1 detik).
- **Sinkronisasi & Cache Lokal:** Karena hanya ada 1 gedung dan 1 perangkat, sinkronisasi template antar gedung tidak diperlukan pada tahap ini (cadangan template opsional dapat disimpan di server). ESP32-S3 menyimpan **cache slot** (`slot_id`, `id_dosen`, `nama`, `status aktif`) di LittleFS internal dan memperbaruinya saat online.

### 3.3 Subsistem Kamera & Face Recognition (ESP32-CAM + Server ML)

Subsistem kamera melengkapi sidik jari untuk mencegah titip absen (spoofing optik) dan menjadi cadangan saat jari gagal dibaca:

- **Akuisisi Gambar di Perangkat:** Kamera OV2640 sudah terhubung internal di PCB **ESP32-CAM** (tanpa kabel DVP eksternal). ESP32-CAM mematikan WiFi dan bekerja sebagai modul kamera UART (`GPIO 10/11` di ESP32-S3 ↔ `GPIO 14/13` di ESP32-CAM): menerima perintah `CAPTURE` dan mengirim byte JPEG ke ESP32-S3.
- **Pipeline ML di Server Lokal (CPU / ONNX Runtime):** Seluruh pemrosesan ML dijalankan di server lokal (atau laptop saat demo) menggunakan CPU—tidak di mikrokontroler:
  1. *Face detection & alignment* untuk menemukan dan merapikan area wajah dari JPEG.
  2. *Passive liveness* (misalnya **MiniFASNet / Silent-Face-Anti-Spoofing**) untuk mendeteksi keaslian wajah dan menolak foto cetak atau layar ponsel tanpa meminta dosen berkedip/membuka mulut.
  3. *Face embedding & matching* (misalnya **InsightFace/ArcFace** atau **FaceNet**) yang mengubah wajah menjadi vektor embedding untuk dicocokkan dengan database: pada alur normal menggunakan pencocokan **1:1** terhadap `id_dosen`, sedangkan pada alur fallback menggunakan pencocokan **1:N** terhadap ±50 dosen dengan ambang skor lebih ketat, pemeriksaan selisih skor kandidat #1 dan #2, serta *multi-frame voting*.
- **Privasi Data Wajah:** Data wajah utama di database disimpan sebagai vektor embedding. Foto audit sementara (khusus mode fallback face-only) disarankan dihapus otomatis maksimal 30 hari.

### 3.4 Alur Pengecualian (Fallback & Mode Offline)

#### A. Alur Fallback (Sidik Jari Gagal 3 Kali — Online)

Jika pembacaan sidik jari gagal 3 kali berturut-turut (misalnya jari basah/kotor), sistem tetap mengingat tipe absen awal (MASUK atau KELUAR), lalu OLED menampilkan pilihan:

- Tekan tombol **MASUK (1x)** untuk beralih ke mode **wajah saja (face-only)** — ESP32-S3 meminta ESP32-CAM mengambil beberapa frame untuk pencocokan **1:N** + *passive liveness* di server. Jika lolos, absensi dicatat dengan penanda `fallback` di log untuk audit.
- Tekan tombol **KELUAR (1x)** untuk mencoba ulang scan sidik jari.
- Jika gagal 3 kali berturut-turut pada mode *face-only*, OLED menampilkan pesan gagal dan mengarahkan dosen menghubungi admin.

#### B. Alur Mode Offline (Sidik Jari Saja)

Mode offline aktif saat WiFi atau server lokal tidak tersedia. Kamera dan *face-only* fallback tidak dipakai karena verifikasi wajah dan *passive liveness* berjalan di server.

1. Perangkat mendeteksi server tidak tersedia (dari heartbeat/timeout) dan menampilkan status offline di OLED.
2. Dosen menekan MASUK/KELUAR dan menempelkan jari; AS608 mencocokkan sidik jari secara lokal dan mengembalikan `slot_id`.
3. ESP32-S3 memeriksa `slot_id` di cache LittleFS (jika tidak dikenal/nonaktif, tampilkan gagal) lalu menjalankan anti-dobel lokal 4 menit bila jam perangkat valid.
4. Event disimpan ke antrean LittleFS internal sebagai `pending` (`event_id`, `slot_id`, `user_id`, tipe, timestamp, `offline=true`, `method=fingerprint_offline`) tanpa foto wajah. OLED menampilkan nama dosen dan *"Tersimpan offline"*; LED menyala.
5. Saat online kembali, ESP32-S3 menyinkronkan waktu dan mengunggah antrean dalam batch. Server menolak duplikat berdasarkan `event_id`, mencatatnya sebagai `pending_review` untuk ditinjau admin di dashboard, lalu perangkat menghapus event yang sudah dikonfirmasi.
6. Jika antrean hampir penuh, perangkat memberi peringatan; jika penuh, scan baru ditolak terkontrol tanpa menghapus data lama diam-diam.

### 3.5 Alternatif Alur yang Sempat Dipertimbangkan

- Penentuan masuk/keluar otomatis oleh server tanpa tombol: Dicatat sebagai opsi alternatif, namun tidak dipilih agar konfirmasi di layar perangkat tetap jelas bagi dosen.
- Liveness aktif (tantangan acak seperti kedip 2x atau buka mulut): Lebih tahan terhadap video replay, namun tidak dijadikan default karena menambah durasi (target < 30 detik) dan kompleksitas UX.

## 4. Arsitektur Hardware & Skema Rangkaian

### 4.1 Pilihan Hardware Final (ESP32-S3 DevKit + ESP32-CAM OV2640)

| Komponen | Pilihan | Sumber | Estimasi Harga (Rp) | Alasan |
| --- | --- | --- | --- | --- |
| Board utama | ESP32-S3 DevKit | Lab | 0 | Sudah tersedia di lab dan sesuai format; banyak GPIO, USB native, dan mendukung deep sleep wake |
| Modul kamera UART | ESP32-CAM + OV2640 onboard + shield downloader ESP32-CAM-MB | Baru | 31.700 | Lebih murah dan rapi dibanding modul OV2640 lepas (kamera sudah terpasang internal tanpa 16+ kabel DVP di breadboard); WiFi dimatikan |
| Sensor sidik jari | AS608 (R307/AS608) | Baru | 180.000 | Harga sesuai tautan toko; cukup untuk 100–1000 template |
| Display | OLED 0.96" SSD1306 (I2C) | Baru | ~25.000 | Murah, cukup untuk status dan antrean |
| Penyimpanan offline | LittleFS di flash internal ESP32-S3 | Bawaan board | 0 | Antrean absensi offline tanpa SD card; template sidik jari tetap di AS608 |
| Aktuator | LED + resistor 220 Ω | Lab | 0 | Indikator visual langsung di GPIO ESP32-S3; dapat dikontrol dari dashboard |
| Input | 2 push button (MASUK/KELUAR) | Lab | 0 | Terhubung langsung ke GPIO ESP32-S3 (tanpa PCF8574) |
| Casing | Casing 3D print/plastik, terminal block, baut | Baru | ~50.000 | Wajib untuk enclosure dan pemasangan aman |
| Perakitan | Kabel penghubung, konektor, standoff | Baru | ~10.000 | Perakitan kokoh di dalam casing |
| Daya utama | Adaptor/casan USB Type-C 5V 2A + kabel | Lab | 0 | Sudah tersedia di lab; catu daya utama dari stopkontak untuk ESP32-S3, ESP32-CAM, dan AS608 |
| Daya alternatif (opsional) | Paket baterai: TP4056 berproteksi + baterai Li-ion + holder + sakelar | Baru | 30.000 (opsional) | Alternatif daya portabel; perlu boost 5 V; tidak masuk total wajib |

Estimasi total komponen wajib sekitar **Rp296.700** (casan USB Type-C 5V 2A sudah tersedia di lab). Dengan estimasi ongkos kirim Rp20.000, total menjadi sekitar **Rp316.700**, di bawah batas Rp400.000 dengan sisa **Rp83.300**. Paket baterai (Rp30.000) adalah satu-satunya item opsional: dengan adaptor lab + baterai atau baterai saja total menjadi sekitar Rp346.700 (belum termasuk modul boost 5V). Rincian lengkap ada di dokumen BOM & RAB.

Alternatif Raspberry Pi dan XIAO ESP32-S3 Sense tidak dipilih untuk tahap ini karena biaya dan kebutuhan pin. Penggunaan ESP32-S3 DevKit dari lab sebagai pengendali utama sudah sesuai dengan format.

### 4.2 Skema Rangkaian (Finalisasi Fritzing — ESP32-S3 DevKit + ESP32-CAM)

Board utama: **ESP32-S3 DevKit** (dari lab) terhubung dengan **ESP32-CAM OV2640** hanya melalui **4 kabel** (`5V`, `GND`, `TX→RX`, `RX←TX`). Seluruh sensor, layar, tombol, dan LED terhubung langsung ke ESP32-S3. Catu daya utama 5 V melalui adaptor USB 5V 2A. Shield ESP32-CAM-MB dipakai saat upload firmware ESP32-CAM.

| Komponen | Pin ESP32-S3 DevKit | Interface / Catatan |
| --- | --- | --- |
| ESP32-CAM (modul kamera UART) | GPIO 10 (TX S3 → RX CAM), GPIO 11 (RX S3 ← TX CAM) | Hubungkan ke GPIO 14 (RX) dan GPIO 13 (TX) di ESP32-CAM agar kabel tidak perlu dilepas saat upload USB; logika 3,3 V; VCC 5 V + GND bersama |
| Sensor sidik jari R307/AS608 | GPIO 17 (TX S3 → RX AS608), GPIO 18 (RX S3 ← TX AS608) | UART2; VCC 5 V + GND; pastikan tegangan TX AS608 = 3,3 V sebelum dipasang ke GPIO 18 |
| OLED 0.96" SSD1306 | GPIO 8 (SDA), GPIO 9 (SCL) | I2C (0x3C/0x3D); VCC 3,3 V + GND |
| Tombol MASUK | GPIO 14 | Input pull-up (internal/eksternal), active-low ke GND; mendukung wake dari deep sleep |
| Tombol KELUAR | GPIO 15 | Input pull-up (internal/eksternal), active-low ke GND; mendukung wake dari deep sleep |
| LED + resistor 220 Ω | GPIO 6 | Output digital; dapat dikontrol dari dashboard |
| Power | 5V / 3V3 / GND | Adaptor USB 5V 2A mencatu ESP32-S3 dan ESP32-CAM; kapasitor dekopling dekat rel 5 V; GND semua modul terhubung bersama |

#### Ringkasan Pemakaian Pin ESP32-S3 (Terpakai vs Tersedia)

| Kategori Pin (ESP32-S3 DevKitC-1) | Jumlah | Daftar GPIO | Keterangan |
| --- | --- | --- | --- |
| **Terpakai di proyek ini** | **9 GPIO** | `6, 8, 9, 10, 11, 14, 15, 17, 18` | LED (`6`), OLED I2C (`8, 9`), UART ESP32-CAM (`10, 11`), tombol MASUK/KELUAR (`14, 15`), UART AS608 (`17, 18`) |
| **Masih bebas & aman dipakai** | **±14–18 GPIO** | `1, 2, 4, 5, 7, 12, 13, 16, 21` serta `38–42, 47` | Tersedia untuk pengembangan lanjutan (misalnya LDR, buzzer, atau RTC DS3231); cek apakah `38` atau `48` dipakai LED RGB board |
| **Dicadangkan sistem (hindari)** | **±17–21 GPIO** | `0, 3, 19, 20, 26–37, 43–46, 48` | USB native (`19, 20`), UART0 (`43, 44`), strapping boot (`0, 3, 45, 46`), LED RGB (`48`/`38`), serta Flash/PSRAM internal (`26–37`, tergantung varian modul) |

Dengan hanya **9 GPIO terpakai** dan **±14–18 GPIO bebas tersisa**, ESP32-S3 DevKit memiliki ruang pin yang sangat lega sehingga tidak memerlukan expander I/O tambahan (PCF8574).

#### Koneksi Internal Kamera OV2640 pada ESP32-CAM

Kamera OV2640 sudah tersambung internal di PCB ESP32-CAM (SCCB GPIO 26/27, DVP XCLK/PCLK/VSYNC/HREF/D0–D7, PWDN GPIO 32, Flash LED GPIO 4). Tidak ada kabel DVP/SCCB eksternal menuju ESP32-S3. Di Fritzing, gambar ESP32-CAM + OV2640 sebagai satu blok modul kamera yang terhubung ke ESP32-S3 lewat 4 kabel (`5V`, `GND`, `TX`, `RX`).

Catatan: verifikasi ulang pinout varian ESP32-S3 DevKit fisik sebelum wiring (pastikan `GPIO 8, 9, 10, 11, 14, 15, 17, 18` tidak bentrok dengan pin PSRAM/RGB LED bawaan board). Jangan hubungkan relay 220 V tanpa inspeksi dosen/asisten. Mode offline memakai LittleFS di flash internal ESP32-S3; slot microSD pada ESP32-CAM dibiarkan kosong.

### 4.3 Catu Daya

Mode utama: stopkontak 220 V -> casan/adaptor USB Type-C 5V 2A (dari lab) -> rel daya 5 V untuk ESP32-S3, ESP32-CAM, dan AS608. Adaptor mengubah listrik dinding menjadi 5 V DC yang aman; tidak ada sambungan 220 V langsung ke rangkaian. Karena ESP32-S3 (WiFi), ESP32-CAM (kamera OV2640), dan AS608 dapat menarik lonjakan arus cukup besar secara bersamaan, gunakan adaptor 5V 2A yang stabil dan kabel pendek berkualitas baik (serta kapasitor dekopling) agar tidak terjadi brownout/reset. Casan USB Type-C biasa sudah tersedia di lab (Rp0).

Mode alternatif: baterai Li-ion dengan modul TP4056 berproteksi, holder baterai, dan sakelar. Paket ini opsional (Rp30.000), dipakai untuk daya portabel saat demo atau bila stopkontak tidak tersedia. Baterai diisi melalui USB 5 V. Karena TP4056 mengeluarkan tegangan baterai sekitar 3,7 V, ESP32-CAM memerlukan modul boost 5 V atau power bank 5 V; paket Rp30.000 di RAB belum termasuk boost. Wajib memakai baterai berproteksi dan modul TP4056 yang memiliki proteksi; letakkan di dalam casing dengan ventilasi yang baik. Jangan memakai baterai tanpa modul pengisian berproteksi.

Pengukuran: arus diukur pada mode aktif dan deep sleep untuk menghitung perkiraan umur baterai. Bila memakai adaptor USB, ukur daya masuk perangkat dengan USB power meter atau multimeter.

### 4.4 Plan B: Alternatif Raspberry Pi 4 / Pi 5 (Komponen Sama)

Jika tersedia unit **Raspberry Pi 4 / Pi 5 (aset kampus, Rp0)** dan tim ingin menjalankan seluruh sistem tanpa laptop terpisah, **Plan B** mengganti **ESP32-S3 DevKit** dengan **Raspberry Pi** sebagai pengendali utama sekaligus server lokal, sambil **tetap memakai seluruh komponen BOM v2 yang sama** (`ESP32-CAM + shield MB`, `AS608`, `OLED 0.96"`, 2 tombol, dan LED)—tanpa perlu membeli R503, OLED 2.42", atau kamera CSI.

#### Koneksi Komponen ke Raspberry Pi 4 / Pi 5

| Komponen (Sama dengan Plan A) | Koneksi ke Raspberry Pi | Catatan |
| --- | --- | --- |
| ESP32-CAM + Shield MB | **Port USB Pi** (kabel Micro-USB) | Terbaca sebagai `/dev/ttyUSB0`; daya dan transfer JPEG lewat 1 kabel USB (tanpa kabel jumper) |
| Sensor Sidik Jari AS608 | `5V` (Pin 2), `GND` (Pin 6), `TX` → `GPIO 15 / RXD` (Pin 10), `RX` ← `GPIO 14 / TXD` (Pin 8) | Matikan serial console di `raspi-config`; pastikan tegangan TX AS608 = 3,3 V sebelum ke Pin 10 |
| OLED 0.96" SSD1306 (I2C) | `3,3V` (Pin 1), `GND` (Pin 9), `SDA` → `GPIO 2` (Pin 3), `SCL` → `GPIO 3` (Pin 5) | Bus I2C standar Raspberry Pi |
| Tombol MASUK | `GPIO 17` (Pin 11) ke `GND` | Pull-up software |
| Tombol KELUAR | `GPIO 27` (Pin 13) ke `GND` | Pull-up software |
| LED + resistor 220 Ω | `GPIO 22` (Pin 15) → `220 Ω` → LED → `GND` | Output digital |

#### Kelebihan (Pros) Plan B

- **Tidak perlu membeli komponen tambahan:** Seluruh komponen pada daftar BOM & RAB tetap terpakai (tidak ada pemborosan jika beralih dari Plan A ke Plan B).
- **Tanpa laptop terpisah:** Face recognition, passive liveness, database, dan dashboard berjalan langsung di Raspberry Pi.
- **Mode offline lebih lengkap:** Karena model ML berjalan lokal di Pi, verifikasi wajah + passive liveness tetap bisa berjalan saat WiFi kampus mati.
- **Satu stack bahasa (Python):** Kontrol GPIO/UART/I2C, pengambilan gambar dari ESP32-CAM, pipeline ML, API, dan dashboard cukup ditulis dalam Python.

#### Kekurangan & Catatan (Cons) Plan B

- **Butuh adaptor & microSD khusus Pi:** Adaptor `5V 2A` di RAB tidak cukup untuk Pi 4 (`5V 3A`) atau Pi 5 (`5V 5A`); paket pinjaman Pi kampus perlu sudah menyertakan adaptor dan microSD OS-nya.
- **Daya *always-on* (tanpa *deep sleep*):** Tidak seperti ESP32-S3 yang bisa tidur (< 0,1 W) atau memakai baterai kecil TP4056, Raspberry Pi terus menyala (~3–8 W siaga, puncak ~10–15 W saat ML) sehingga wajib memakai listrik stopkontak.
- **Waktu boot & risiko cabut listrik:** Linux butuh ~20–40 detik untuk boot dan perlu *clean shutdown* sebelum listrik dicabut agar microSD tidak korup.

#### Checklist Sebelum Menjalankan Plan B

1. **Pastikan kelengkapan pinjaman Pi kampus:** Pastikan unit Raspberry Pi 4/5 dari kampus sudah termasuk adaptor bawaan (`5V 3A` untuk Pi 4 atau `5V 5A` untuk Pi 5) dan microSD OS agar tidak menambah biaya di luar batas Rp400.000.
2. **Ukur tegangan TX AS608 (3,3 V):** Pin `GPIO 15 (RXD)` Raspberry Pi tidak toleran 5 V; pastikan keluaran TX AS608 adalah **3,3 V** dengan multimeter sebelum dihubungkan ke Pin 10.
3. **Matikan serial login console di Raspberry Pi OS:** Nonaktifkan serial login console pada `/dev/serial0` melalui `raspi-config` agar output login Linux tidak bentrok dengan komunikasi UART sensor AS608.

## 5. Spesifikasi Komponen

Board Utama — ESP32-S3 DevKit (dari Lab): Mikrokontroler dual-core 32-bit dengan WiFi 2.4 GHz, USB native, flash internal untuk LittleFS, dan jumlah GPIO yang cukup untuk menghubungkan AS608, OLED, 2 tombol, LED, serta tautan UART ke ESP32-CAM secara langsung tanpa expander I/O. Mendukung deep sleep dengan wake dari tombol.

Modul Kamera UART — ESP32-CAM (OV2640 Onboard) + Shield ESP32-CAM-MB: Board kamera dengan OV2640 2 MP yang sudah tersambung internal di PCB (SCCB + parallel DVP 8-bit, PSRAM 4 MB, flash LED GPIO 4) serta shield downloader CH340 untuk upload firmware. Pada rancangan ini, WiFi ESP32-CAM dimatikan dan board hanya menjalankan firmware sederhana untuk menangkap gambar JPEG saat diminta ESP32-S3 lewat UART. Slot microSD dibiarkan kosong.

Sensor Sidik Jari — R307/AS608: Sensor sidik jari optik dengan antarmuka UART TTL (3,3 V/5 V), kapasitas template umumnya 100–1000 tergantung varian. Pastikan varian memiliki kapasitas minimal 200 slot dan konektor yang sesuai. Sensor ini cukup untuk prototipe dan demo, tetapi lebih rentan terhadap spoofing dibanding sensor kapasitif; karena itu verifikasi wajah dan passive liveness tetap dipakai.

Penyimpanan Offline — LittleFS Internal ESP32-S3 (Tanpa SD Card): Flash internal ESP32-S3 menyediakan partisi LittleFS (direncanakan 1–1,5 MB). Satu event sekitar 200–500 byte; dengan overhead filesystem, 1 MB cukup untuk sekitar 1.700–2.600 event, sehingga 1–1,5 MB cukup untuk sekitar 1.700–3.900 event atau sekitar 17–39 hari pada 100 event per hari. Mode ini tidak menyimpan foto wajah dan tidak menyimpan template sidik jari; template tetap di AS608. Antrean dibaca dan dikirim per batch agar RAM tidak penuh. Ukuran partisi final dicek setelah ukuran firmware final diketahui.

Layar OLED — 0.96" SSD1306 (128x64, I2C): Layar kecil dan murah untuk menampilkan status, nama dosen, pesan fallback, dan error. Terhubung langsung ke pin I2C ESP32-S3 (`GPIO 8/9`, alamat `0x3C`/`0x3D`). Layar perlu diredupkan atau dimatikan saat siaga untuk mencegah burn-in.

Tombol Fisik (2 unit): Push button momentary (normally open) untuk MASUK dan KELUAR, terhubung langsung ke `GPIO 14` dan `GPIO 15` ESP32-S3 (active-low ke GND dengan pull-up dan debounce pada kode).

LED Indikator: LED dari kit lab dengan resistor 220 Ω, terhubung ke `GPIO 6` ESP32-S3. LED dapat dikendalikan dari dashboard sebagai aktuator jarak jauh dan indikator status. Flash LED onboard ESP32-CAM (`GPIO 4`) dapat dipakai sebagai penerang wajah tambahan.

Adaptor USB 5V 2A: Adaptor dinding dengan keluaran USB 5V 2A untuk catu daya utama ESP32-S3, ESP32-CAM, dan AS608. Pilih adaptor dan kabel berkualitas baik yang cukup untuk lonjakan arus saat WiFi, kamera, sensor, dan OLED aktif bersamaan.

Paket Baterai Alternatif (Opsional): Paket berisi modul TP4056 berproteksi, baterai Li-ion berproteksi, holder baterai, dan sakelar. Baterai diisi melalui USB 5 V. Karena TP4056 mengeluarkan tegangan baterai sekitar 3,7 V, ESP32-CAM memerlukan modul boost 5 V atau power bank 5 V; paket Rp30.000 di RAB belum termasuk boost. Paket ini adalah alternatif saat daya portabel diperlukan; tidak wajib untuk operasi normal dari stopkontak.

Perlengkapan Perakitan & Casing: Kabel penghubung, konektor, standoff dan baut M2.5, serta casing cetak 3D atau kotak plastik (didesain di Blender dengan akses servis dari belakang agar aman di area lobby dan mempermudah akses USB/ventilasi).

## 6. Perangkat Lunak, Data & Dashboard Admin

### 6.1 Server Lokal & Pipeline ML

Peran server: Menjalankan REST API, database, pencocokan wajah (1:1 dan 1:N), passive liveness, serta sinkronisasi waktu (NTP lokal). Untuk beban 1 perangkat dan ±50 dosen (pencarian vektor 1:N hanya membandingkan sekitar 50 embedding), CPU laptop/PC kampus yang layak sudah mencukupi tanpa GPU khusus. Server juga menyediakan endpoint sinkronisasi batch (misalnya `POST /api/attendance/sync`) untuk menerima event offline pending dan mengembalikan daftar `event_id` yang sudah diterima.

Kandidat model (pilihan umum untuk diuji di prototipe): Model embedding wajah ringan berbasis CPU (misalnya keluarga InsightFace/ArcFace atau FaceNet dalam format ONNX Runtime) yang dipadukan dengan model passive anti-spoofing ringan (misalnya MiniFASNet/Silent-Face-Anti-Spoofing). Pilihan final dan ambang skor ditetapkan berdasarkan hasil pengujian wajah dosen asli.

### 6.2 Struktur Data Dasar (Tanpa Tabel Jadwal/Matkul)

- dosen: id, nama, NIP/NIDN, status aktif, waktu absen terakhir (last_seen_at), waktu notifikasi tidak aktif (inactive_notified_at).
- biometrik: id_dosen, nomor slot jari di R307/AS608, cadangan template sidik jari (opsional untuk backup), vektor embedding wajah, serta waktu pendaftaran.
- gedung: id, nama gedung (Gedung A).
- perangkat: id perangkat, id gedung, jenis platform (ESP32-S3 + ESP32-CAM), sumber daya (adaptor USB atau baterai), status online/offline, waktu sinkron terakhir, ukuran antrean offline, versi firmware.
- log_absensi: id, event_id (unik), id_dosen, id_perangkat, tanggal, waktu, tipe (MASUK/KELUAR), metode (fp+face / face-only / fingerprint_offline), skor kecocokan wajah, skor liveness, path foto audit sementara (khusus fallback, opsional), status offline, waktu perangkat (device_timestamp), waktu sinkron (synced_at), status verifikasi (verified / pending_review / rejected), penanda edit manual beserta catatan admin.
- cache_slot (LittleFS perangkat): slot_id, id_dosen, nama, status aktif, updated_at.
- antrean_offline (LittleFS perangkat): event_id, slot_id, user_id, tipe, timestamp, offline, status; tidak berisi template sidik jari.
- admin_users: id, kredensial, hak akses admin, serta log perubahan manual.

### 6.3 Fitur Dasar Dashboard Admin

(Platform web dashboard atau aplikasi mobile/APK ditentukan pada tahap implementasi.)

- Manajemen data dosen (tambah, ubah, nonaktifkan, hapus) dan alur pendaftaran sidik jari (3x scan per jari) serta foto wajah.
- Pengaturan hak akses admin.
- Pemantauan log absensi dan koreksi manual (mengisi jam absen keluar kosong atau mencatat izin/sakit/cuti).
- Menampilkan absensi offline dengan status pending review dan menandai event yang perlu ditinjau admin.
- Daftar peringatan dosen tidak aktif selama 2 bulan dengan pilihan tindakan admin (simpan, nonaktifkan, atau hapus; opsi hapus otomatis 3 bulan kemudian jika diabaikan).
- Rekap kehadiran harian/bulanan serta fitur cetak/ekspor laporan ke format PDF dan CSV.

## 7. Tahapan Kerja & Rencana Uji Prototipe

Agar anggaran tidak terbuang pada komponen yang kurang cocok, perakitan dilakukan bertahap dengan membangun dan menguji 1 unit prototipe terlebih dahulu. Unit yang sama dipakai sebagai perangkat final untuk 1 gedung.

### 7.1 Checklist Pemeriksaan Sebelum Implementasi

Sebelum mulai merakit dan menulis firmware penuh, lakukan 5 pemeriksaan berikut:

1. **Cek tegangan TX sensor sidik jari (AS608):** Ukur tegangan pin `TX` AS608 dengan multimeter saat diberi daya 5 V. Pastikan keluaran logikanya **3,3 V** (bukan 5 V) sebelum dihubungkan ke `GPIO 18` ESP32-S3 agar pin MCU tidak rusak.
2. **Gunakan adaptor 5V 2A yang stabil:** Jangan hanya mengandalkan port USB laptop saat pengujian; lonjakan arus saat WiFi, kamera, dan AS608 aktif bersamaan dapat menyebabkan reset atau brownout. Pastikan `GND` semua modul terhubung bersama.
3. **Verifikasi pinout fisik board ESP32-S3:** Pastikan `GPIO 8, 9, 10, 11, 14, 15, 17, 18` tersedia di header dan tidak bentrok dengan pin PSRAM atau LED RGB bawaan pada varian board ESP32-S3 DevKit yang digunakan.
4. **Uji transfer foto UART lebih dulu:** Buat uji coba minimal 2 board (`CAPTURE` dari ESP32-S3 -> ESP32-CAM mengirim byte JPEG pada baud rate `921600` bps) dan pastikan JPEG diterima utuh sebelum mengintegrasikan sidik jari, OLED, dan server.
5. **Konfirmasi syarat "2 sensor berbeda" ke dosen/asisten:** Karena LDR dihapus, pastikan kombinasi **sidik jari + kamera** memenuhi syarat minimal dua sensor/besaran berbeda (penggunaan board utama ESP32-S3 DevKit dari lab sudah sesuai dengan format).

### 7.2 Tahapan Pengerjaan & Pengujian Wajib

Tahapan pengerjaan:

1. Verifikasi komponen lab (ESP32-S3 DevKit, casan/adaptor USB Type-C 5V 2A, breadboard, jumper, resistor, push button, LED) dan siapkan paket ESP32-CAM OV2640 + shield MB; kunci daftar komponen di spreadsheet BOM.
2. Pengadaan komponen baru untuk 1 unit (paket ESP32-CAM OV2640 + shield MB, AS608, OLED 0.96", casing, dan perlengkapan rakit) dan penyiapan server lokal.
3. Perakitan dan pengkabelan sesuai skema Fritzing, pemrograman firmware ESP32-S3 (termasuk antrean offline LittleFS) serta firmware kamera UART pada ESP32-CAM, dan pengujian fungsi perangkat + ML + dashboard.
4. Evaluasi hasil uji, pengukuran dimensi fisik komponen dengan jangka sorong, desain/cetak casing di Blender, dan pengukuran arus.
5. Pemasangan unit yang sudah lolos uji di lobby Gedung A.

Daftar pengujian wajib sebelum finalisasi 1 unit:

- Uji pendaftaran dan verifikasi sidik jari R307/AS608, kapasitas slot, dan waktu scan.
- Uji transfer frame JPEG via UART antara ESP32-CAM dan ESP32-S3 (kecepatan, keutuhan frame, dan timeout).
- Uji jarak fokus dan sudut kamera OV2640 saat tangan dosen menempel di sensor sidik jari (termasuk kondisi cahaya lobby).
- Uji layar OLED (I2C), 2 tombol fisik, dan LED (termasuk wake dari deep sleep pada ESP32-S3).
- Uji kestabilan daya ESP32-S3 + ESP32-CAM + AS608 saat WiFi dan kamera aktif dan pastikan tidak ada reset atau brownout.
- Uji akurasi dan latensi verifikasi wajah (1:1 dan 1:N fallback) serta passive liveness pada CPU server.
- Uji total durasi satu siklus absen (target < 30 detik), anti-dobel 4 menit, timeout tombol 15 detik, dan alur gagal 3x.
- Uji koneksi WiFi, reconnect otomatis, pengiriman status error saat sensor gagal dibaca, dan heartbeat online/offline.
- Uji mode offline: putuskan WiFi/server, scan sidik jari, pastikan OLED menampilkan "Tersimpan offline", event tersimpan di LittleFS, tidak ada foto yang disimpan, antrean tetap ada setelah reboot, dan event terunggah saat online tanpa duplikat berdasarkan `event_id`.
- Uji batas antrean LittleFS: peringatan saat hampir penuh dan penolakan terkontrol saat penuh tanpa menghapus data lama diam-diam.
- Uji suhu operasi perangkat di dalam casing tertutup, pembacaan OLED, tombol, LED, dan flash LED onboard dari dashboard.
- Uji konsumsi arus pada mode adaptor USB dan mode baterai (bila dipakai), lalu hitung estimasi umur baterai.

## 8. Daftar Risiko Utama & Mitigasi

| Risiko | Dampak | Mitigasi |
| --- | --- | --- |
| Sensor sidik jari optik R307/AS608 mudah kotor atau basah | Pembacaan gagal dan antrean melambat | Bersihkan sensor berkala, sediakan lap, dan gunakan fallback face-only setelah gagal 3x |
| Sensor sidik jari optik rentan spoofing | Titip absen dengan cetakan atau foto sidik jari | Kombinasikan dengan verifikasi wajah dan passive liveness; terapkan ambang ketat |
| Kualitas gambar OV2640 rendah saat cahaya lobby kurang | Akurasi wajah dan liveness turun | Sesuaikan posisi/sudut kamera, gunakan flash LED onboard bila perlu, dan gunakan multi-frame voting |
| Kapasitas template R307/AS608 lebih kecil dari perkiraan | Slot tidak cukup untuk 50 dosen x 2 jari | Pilih varian minimal 200 slot; bila perlu daftarkan 1 jari per dosen atau ganti varian dengan kapasitas lebih besar |
| Dua firmware terpisah (ESP32-S3 dan ESP32-CAM) serta transfer JPEG via UART | Pengiriman frame gagal atau ukuran firmware tidak sinkron | Gunakan protokol UART sederhana dengan header panjang byte + checksum, matikan WiFi di ESP32-CAM, dan uji transfer lebih awal |
| Tegangan logika TX AS608 melebihi 3,3 V | Pin RX ESP32-S3 (`GPIO 18`) bisa rusak | Ukur tegangan TX AS608 sebelum dihubungkan; tambahkan pembagi tegangan/level shifter jika keluaran 5 V |
| Daya tidak stabil saat WiFi, kamera, dan AS608 aktif | Board reset atau brownout, gambar gagal | Pakai adaptor 5V 2A, kabel pendek, kapasitor dekopling, dan uji arus puncak |
| Kebutuhan minimal dua sensor berbeda setelah LDR dihapus | Sidik jari dan kamera sama-sama biometrik; penilaian format bisa meminta sensor besaran lain | Konfirmasi ke dosen/asisten; siapkan opsi menambah sensor cahaya LDR bila diwajibkan |
| Baterai Li-ion tanpa proteksi atau panas saat pengisian | Kerusakan perangkat atau risiko terbakar | Gunakan baterai berproteksi, TP4056 berproteksi, holder, sakelar, dan casing berventilasi; uji suhu saat pengisian |
| Casing terlalu panas atau kamera terhalang | Perangkat tidak stabil atau wajah tidak terbaca | Beri ventilasi, uji suhu dalam casing tertutup, dan atur posisi kamera sebelum finalisasi |
| Template sidik jari gagal dicadangkan ke server | Data sidik jari hilang jika sensor diganti | Daftarkan ulang di sensor; uji pencadangan template ke server saat prototipe |
| WiFi lobby lemah atau server mati | Data absensi tertunda | Reconnect otomatis, simpan event sebagai `pending` di LittleFS, unggah ulang saat koneksi pulih dengan `event_id` unik, dan tampilkan status offline di OLED |
| Mode offline tidak dapat menjalankan verifikasi wajah dan passive liveness | Absensi sementara hanya berbasis sidik jari dan lebih rentan titip absen | Simpan sebagai `pending`, tampilkan di dashboard untuk ditinjau admin; verifikasi wajah hanya berlaku untuk absensi online dan pendaftaran biometrik tetap online |
| Antrean LittleFS penuh atau waktu bergeser setelah listrik padam | Event baru tertolak atau waktu absensi tidak akurat | Batasi ukuran antrean, beri peringatan dini, sinkronkan waktu saat online, dan tandai waktu tidak pasti; RTC ditunda ke tahap lanjutan |

## 9. Daftar Harga & Tautan Pembelian (BOM & RAB)

Rincian daftar komponen, jumlah untuk 1 gedung, kolom harga satuan, subtotal, tautan toko/marketplace, dan tanggal pengecekan dikelola secara terpisah agar mudah diperbarui sesuai harga pasar saat pengajuan dana:

[Tautan Spreadsheet BOM & RAB: BOM & RAB - Sistem Absensi Dosen IoT](./rab_v2.md)

(Harga pada daftar BOM & RAB di atas masih berupa estimasi, kecuali AS608 (Rp180.000) dan paket ESP32-CAM OV2640 + shield MB (Rp31.700) yang memakai tautan toko yang diberikan. Sebelum pengadaan, ganti tautan pencarian komponen lain dengan tautan produk final dan cek harga terbaru, ongkos kirim, serta ketersediaan stok. Estimasi total mode adaptor USB lab saat ini sekitar Rp316.700 termasuk ongkos kirim, di bawah batas Rp400.000 dengan sisa Rp83.300. Paket baterai alternatif menambah Rp30.000 menjadi sekitar Rp346.700 (belum termasuk boost 5V). Mode offline memakai LittleFS internal ESP32-S3, sehingga tidak menambah komponen atau biaya.)

## 10. Pembagian Peran & Rencana Kerja Kelompok

Pembagian peran berikut mengikuti struktur 6 anggota (3 pasangan kerja) dan dapat disesuaikan jika jumlah anggota kelompok mengikuti ketentuan standar 3 orang pada format:

| Peran / Sub-tim | Anggota | Tanggung Jawab Utama |
| --- | --- | --- |
| **Hardware & Mekanik** | Anggota 1 & 2 | Skema Fritzing (`ESP32-S3` + `ESP32-CAM UART` + `AS608` + `OLED` + tombol/LED, atau skema Plan B Raspberry Pi), perakitan, pengukuran dimensi, desain casing di Blender, serta uji daya/arus |
| **Firmware & Keamanan** | Anggota 3 & 4 | Firmware `ESP32-S3` (PlatformIO `.cpp/.h`: `AS608`, `OLED`, tombol/LED, antrean offline LittleFS, reconnect, NVS) + firmware kamera UART `ESP32-CAM`, komunikasi HTTPS/token, serta endpoint API/sinkronisasi server |
| **Server ML, Dashboard & UX** | Anggota 5 & 6 | Pipeline server lokal (face recognition `1:1`/`1:N` + passive liveness ONNX CPU), database, dashboard admin (rekap, `pending_review` offline, kontrol LED, ekspor PDF/CSV), serta uji UX di lobby |

Pengadaan komponen, integrasi end-to-end, pengujian lapangan, dokumentasi teknis, dan penyusunan laporan akhir menjadi tanggung jawab bersama seluruh anggota.

### Rencana Kerja Ringkas

1. Finalisasi proposal, rancangan data/keamanan, dan verifikasi komponen lab (Semua).
2. Desain rangkaian di Fritzing, pengadaan komponen baru 1 unit, dan penyiapan server lokal (Anggota 1–2 untuk hardware/BOM; Anggota 3–6 untuk server).
3. Pembuatan firmware `ESP32-S3` + firmware kamera UART `ESP32-CAM` serta uji transfer JPEG UART (Anggota 3 & 4).
4. Perakitan prototipe di breadboard, pengukuran arus, dan pembuatan casing di Blender (Anggota 1 & 2).
5. Integrasi pipeline ML, API sinkronisasi offline, dan dashboard admin (Anggota 3–6).
6. Pengujian lengkap (alur normal, fallback 3x, mode offline LittleFS, ketahanan WiFi/server putus, dan UX) serta penyusunan laporan akhir (Semua).

## Lampiran: Referensi Teknis

- Datasheet board ESP32-S3 DevKit
- Datasheet board ESP32-CAM (pinout kompatibel AI-Thinker; ESP32-S + OV2640 onboard)
- Datasheet modul sensor sidik jari R307/AS608
- Datasheet modul kamera OV2640
- Datasheet layar OLED 0.96" SSD1306
