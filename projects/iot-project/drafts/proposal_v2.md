# Proposal Rancangan Sistem Absensi Dosen (IoT + Face Recognition)

Versi: Draft 1.2
Tanggal: Desember 2026
Status: Rancangan Teknis Dasar — ESP32-CAM OV2640 (1 gedung)
Daftar Komponen & Anggaran (Terpisah): BOM & RAB - Sistem Absensi Dosen IoT

## 1. Ringkasan Proyek & Ruang Lingkup

Sistem ini dirancang untuk absensi dosen di 1 gedung kampus (area lobby Gedung A), menggunakan 1 perangkat yang melayani absen masuk dan keluar sekaligus, dengan perkiraan jumlah sekitar 50 dosen. Verifikasi utama memakai sidik jari (sensor R307/AS608) yang dilanjutkan verifikasi wajah memakai kamera OV2640 serta passive liveness di server lokal. Absensi mencatat kehadiran per kedatangan ke kampus (jam datang dan jam pulang), bukan per jadwal mata kuliah.

Konfigurasi hardware final memakai paket ESP32-CAM OV2640 + shield downloader ESP32-CAM-MB yang dipilih untuk pengadaan:

- Board dan kamera: ESP32-CAM (ESP32-S, 4 MB PSRAM, flash 4 MB) dengan kamera OV2640 onboard dan shield downloader ESP32-CAM-MB (CH340).
- Sensor sidik jari: R307/AS608.
- Display: OLED 0.96" SSD1306 (I2C), berbagi bus I2C dengan PCF8574.
- Ekspansi I/O: PCF8574 (I2C) untuk 2 tombol, LED, dan PIR opsional.
- Aktuator: LED indikator dari lab (dapat dikontrol dari dashboard); flash LED onboard sebagai penerang tambahan.
- Casing dan perlengkapan rakit untuk 1 perangkat.

Termasuk dalam tahap ini:

- 1 perangkat titik absen (ESP32-CAM dengan kamera OV2640 onboard + shield downloader ESP32-CAM-MB, sensor sidik jari R307/AS608, layar OLED 0.96", PCF8574, 2 tombol fisik, dan LED).
- Catu daya utama dari adaptor USB 5V 2A ke stopkontak; kabel disesuaikan dengan port USB shield ESP32-CAM-MB.
- Opsi baterai alternatif (tidak wajib): paket TP4056 berproteksi + baterai Li-ion + holder + sakelar untuk daya portabel saat demo.
- Mode offline terbatas: sidik jari dicocokkan di sensor AS608, lalu perangkat menyimpan absensi pending di flash internal (LittleFS). Event offline tidak memiliki foto wajah; setelah online, server menandainya untuk ditinjau admin.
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

### 3.1 Alur Normal (Sidik Jari + Wajah)

1. Dosen menekan tombol fisik MASUK atau KELUAR (sistem menyimpan tipe absen untuk sesi aktif).
2. Layar OLED meminta dosen menempelkan jari pada sensor R307/AS608.
3. Sensor mencocokkan sidik jari secara lokal dan mengembalikan ID slot dosen.
4. Perangkat mengaktifkan kamera OV2640 dan mengambil beberapa frame wajah.
5. Frame, ID dosen, ID perangkat, dan tipe absen dikirim ke server lokal kampus melalui WiFi (HTTPS/HTTP dengan token).
6. Server melakukan verifikasi wajah 1:1 terhadap ID tersebut sekaligus pengecekan passive liveness.
7. Jika lolos, data absensi dicatat ke database, OLED menampilkan nama dosen serta waktu absen, dan LED memberi konfirmasi.

### 3.2 Alur Fallback (Sidik Jari Gagal 3 Kali)

Jika pembacaan sidik jari gagal 3 kali berturut-turut, sistem tetap mengingat tipe absen awal (MASUK atau KELUAR).

OLED menampilkan pilihan kepada dosen:

- Tekan tombol MASUK (1x) untuk beralih ke mode scan wajah saja (face-only).
- Tekan tombol KELUAR (1x) untuk mencoba ulang scan sidik jari.

Pada mode face-only, kamera OV2640 mengambil beberapa frame untuk pencocokan 1:N terhadap seluruh data dosen terdaftar disertai passive liveness. Ambang kecocokan dibuat lebih ketat (termasuk pemeriksaan selisih skor antara kandidat teratas dan kedua) guna meminimalkan salah kenal.

Jika berhasil, absensi dicatat dengan penanda metode fallback di log untuk memudahkan audit. Jika gagal 3 kali berturut-turut pada mode face-only, OLED menampilkan pesan gagal dan mengarahkan dosen untuk menghubungi admin.

### 3.3 Passive Liveness

Anti-spoofing menggunakan passive liveness (menganalisis tanda keaslian dari frame tanpa meminta dosen berkedip atau menggerakkan mulut). Pendekatan ini dipilih karena waktu proses lebih cepat dan nyaman, sementara faktor verifikasi utama sudah didukung sidik jari. Pemrosesan liveness dilakukan di server lokal karena ESP32-CAM tidak menjalankan model ML berat secara lokal.

### 3.4 Penyimpanan Template Sidik Jari

Sensor R307/AS608 menyimpan template sidik jari di dalam modul dan mendukung unggah/unduh template melalui UART. Kapasitas template tergantung varian modul (umumnya 100–1000 template; cek datasheet sebelum membeli). Dengan 50 dosen dan 2 jari per dosen, dibutuhkan sekitar 100 slot.

Karena hanya ada 1 gedung dan 1 perangkat, sinkronisasi template antar gedung tidak diperlukan pada tahap ini. Pendaftaran dilakukan sekali di sensor perangkat dengan nomor slot yang konsisten. Template dapat disimpan juga di server sebagai cadangan data. Template sidik jari tidak disimpan di LittleFS atau SD card. ESP32-CAM hanya menyimpan cache slot (slot, id_dosen, nama, status aktif) dan antrean absensi pending di LittleFS internal; cache diperbarui saat online.

### 3.5 Alur Mode Offline (Sidik Jari Saja)

Mode offline dipakai saat WiFi atau server lokal tidak tersedia. Face-only fallback tidak tersedia dalam mode ini karena verifikasi wajah dan passive liveness berjalan di server.

1. Perangkat mendeteksi server tidak tersedia dari heartbeat atau timeout koneksi, lalu menampilkan status offline di OLED.
2. Dosen menekan tombol MASUK atau KELUAR, lalu menempelkan jari. AS608 mencocokkan sidik jari secara lokal dan mengembalikan slot.
3. ESP32-CAM mencari slot di cache lokal. Jika slot tidak dikenal atau dosen tidak aktif, OLED menampilkan pesan gagal.
4. Perangkat menjalankan anti-dobel lokal 4 menit bila jam perangkat valid, lalu membuat event: `event_id`, `slot_id`, `user_id`, tipe, timestamp, `offline=true`, `method=fingerprint_offline`, `verification_status=pending`.
5. Event ditambahkan ke antrean LittleFS. OLED menampilkan nama dosen dan "Tersimpan offline"; LED memberi konfirmasi.
6. Kamera tidak dipakai dan tidak ada foto yang disimpan. Event tetap pending sampai online.
7. Saat online kembali, perangkat menyinkronkan waktu, mengunggah antrean dalam batch, dan server menolak duplikat berdasarkan `event_id`. Server mencatat event sebagai `pending_review` dan menampilkannya di dashboard untuk ditinjau admin, lalu perangkat menghapus event yang sudah dikonfirmasi.
8. Jika antrean hampir penuh, perangkat memberi peringatan. Jika penuh, perangkat menolak scan baru dengan pesan error; data lama tidak dihapus diam-diam.

### 3.6 Alternatif Alur yang Sempat Dipertimbangkan

- Penentuan masuk/keluar otomatis oleh server tanpa tombol: Dicatat sebagai opsi alternatif, namun tidak dipilih agar konfirmasi di layar perangkat tetap jelas bagi dosen.
- Liveness aktif (tantangan acak seperti kedip 2x atau buka mulut): Lebih tahan terhadap video replay, namun tidak dijadikan default karena menambah durasi dan kompleksitas UX.

## 4. Arsitektur Hardware & Skema Rangkaian

### 4.1 Pilihan Hardware Final (ESP32-CAM OV2640)

| Komponen | Pilihan | Sumber | Estimasi Harga (Rp) | Alasan |
| --- | --- | --- | --- | --- |
| Board & kamera | ESP32-CAM + OV2640 onboard + shield downloader ESP32-CAM-MB | Baru | 31.700 | Satu paket hemat; kamera sudah terhubung internal, PSRAM 4 MB, flash 4 MB |
| Sensor sidik jari | AS608 (R307/AS608) | Baru | 180.000 | Harga sesuai tautan toko; cukup untuk 100–1000 template |
| Display | OLED 0.96" SSD1306 (I2C) | Baru | ~25.000 | Murah, cukup untuk status dan antrean |
| Ekspansi I/O | Modul PCF8574 (I2C) | Baru | ~12.000 | Menambah pin untuk 2 tombol, LED, dan PIR opsional karena GPIO header ESP32-CAM terbatas |
| Penyimpanan offline | LittleFS di flash internal ESP32-CAM (4 MB) | Bawaan board | 0 | Antrean absensi offline tanpa SD card; template sidik jari tetap di AS608 |
| Aktuator | LED + resistor via PCF8574 | Lab | 0 | Indikator visual; LED dapat dikontrol dari dashboard |
| Input | 2 push button (MASUK/KELUAR) via PCF8574 | Lab | 0 | Memilih mode absen |
| Casing | Casing 3D print/plastik, terminal block, baut | Baru | ~50.000 | Wajib untuk enclosure dan pemasangan aman |
| Perakitan | Kabel penghubung, konektor, standoff | Baru | ~10.000 | Perakitan kokoh di dalam casing |
| Daya utama | Adaptor USB 5V 2A + kabel sesuai port shield | Baru | 23.000 | Catu daya utama dari stopkontak; ESP32-CAM + kamera + WiFi dapat menarik >300 mA puncak |
| Daya alternatif (opsional) | Paket baterai: TP4056 berproteksi + baterai Li-ion + holder + sakelar | Baru | 30.000 (opsional) | Alternatif daya portabel; perlu boost 5 V; tidak masuk total wajib |

Estimasi total komponen wajib sekitar Rp331.700. Dengan estimasi ongkos kirim Rp20.000, total sekitar Rp351.700, di bawah batas Rp400.000 dengan sisa Rp48.300. Paket baterai (Rp30.000) adalah opsional: dengan adaptor dan baterai total menjadi sekitar Rp381.700 (belum termasuk modul boost 5V), atau Rp358.700 bila adaptor diganti baterai (belum termasuk boost 5V). Bila semua item opsional (PIR, baterai, lampu) dibeli, total menjadi sekitar Rp411.700 (melewati batas Rp11.700; belum termasuk boost 5V). Rincian lengkap ada di `rab_v2.md`.

Alternatif Raspberry Pi dan XIAO ESP32-S3 Sense tidak dipilih untuk tahap ini karena biaya dan kebutuhan pin. Rancangan ini memakai paket ESP32-CAM OV2640 + shield downloader MB yang sudah dipilih untuk pengadaan. Catatan kepatuhan: format.md menyebut ESP32-S3 DevKit dari lab; penggunaan ESP32-CAM perlu dikonfirmasi ke dosen/asisten sebelum finalisasi.

### 4.2 Skema Rangkaian (Finalisasi Fritzing — ESP32-CAM)

Base board: ESP32-CAM (ESP32-S, 4 MB PSRAM, flash 4 MB) dengan kamera OV2640 onboard dan shield downloader ESP32-CAM-MB (CH340). Catu daya utama 5 V melalui adaptor USB 5V 2A; kabel disesuaikan dengan port USB shield (umumnya Micro-USB; cek unit). Shield dipakai untuk upload firmware dan pengujian; daya dapat lewat port USB shield atau pin 5V/GND. Alternatif: paket baterai Li-ion dengan TP4056 berproteksi (opsional; perlu boost 5 V).

| Komponen | Pin ESP32-CAM | Interface / Catatan |
| --- | --- | --- |
| Kamera OV2640 (onboard) | Terhubung internal di PCB; tidak ke header | SCCB dan DVP internal; tidak ada kabel kamera eksternal (detail di bawah) |
| Sensor sidik jari R307/AS608 | GPIO 14 (RX ESP32), GPIO 2 (TX ESP32) | UART2 di-remap; VCC 5 V + GND; logika UART 3.3 V; jangan beri pull-up eksternal pada GPIO 2 |
| Bus I2C (OLED + PCF8574) | GPIO 15 (SDA), GPIO 13 (SCL) | 3.3 V; satu set pull-up 4.7 kΩ ke 3.3 V; OLED 0x3C/0x3D, PCF8574 0x20 |
| OLED 0.96" SSD1306 | I2C 0x3C/0x3D (GPIO 15/13) | Berbagi bus I2C dengan PCF8574; VCC 3.3 V |
| PCF8574 (ekspansi I/O I2C) | I2C 0x20 (GPIO 15/13) | A0/A1/A2 ke GND; P0/P1 tombol MASUK/KELUAR; P2 LED; P3 tidak dipakai; P4 PIR (opsional); VCC 3.3 V |
| Tombol MASUK / KELUAR | PCF8574 P0 / P1 | Active-low ke GND; pull-up 10 kΩ ke 3.3 V; debounce software |
| LED + resistor 220Ω | PCF8574 P2 | Active-low: anoda ke 3.3 V lewat 220 Ω, katoda ke P2; dapat dikontrol dari dashboard |
| PIR (opsional) | PCF8574 P4 | VCC 5 V, GND, OUT ke P4; pastikan level keluaran ≤3.3 V |
| Flash LED onboard | GPIO 4 | Bawaan board; dapat dipakai sebagai penerang wajah atau aktuator opsional; tidak dipakai jika microSD aktif |
| microSD card slot | Tidak dipakai | Biarkan kosong; pin SD mencakup GPIO 2/4/12/13/14/15; GPIO 2/4/13/14/15 dipakai untuk fungsi lain dan GPIO 12 dibiarkan kosong; jangan aktifkan SD di firmware |
| Power | 5V/GND dari adaptor atau shield; 3.3V internal | Adaptor USB 5V 2A; kapasitor dekopling dekat 5V; AS608 VCC 5 V; OLED dan PCF8574 VCC 3.3 V; GND bersama |

Mapping pin di atas adalah mapping final yang menjadi acuan gambar Fritzing. Verifikasi ulang dengan datasheet board ESP32-CAM (pinout kompatibel AI-Thinker) sebelum wiring. GPIO 0 (XCLK kamera dan boot), GPIO 16 (PSRAM CS), GPIO 1/3 (UART0 USB shield), GPIO 33 (LED merah onboard), dan seluruh pin kamera internal tidak boleh dipakai untuk periferal lain. GPIO 12 dibiarkan kosong karena strapping flash.

#### Koneksi Internal Kamera OV2640 (Onboard)

Kamera OV2640 sudah tersambung ke ESP32-CAM di PCB. Tidak ada kabel DVP atau SCCB eksternal. Pin internal berikut tidak tersedia di header untuk periferal lain:

| Grup | Sinyal | GPIO internal ESP32-CAM |
| --- | --- | --- |
| SCCB | SIOD (SDA), SIOC (SCL) | 26, 27 |
| DVP | XCLK, PCLK, VSYNC, HREF | 0, 22, 25, 23 |
| DVP | D0–D7 | 5, 18, 19, 21, 36, 39, 34, 35 |
| Kontrol | PWDN, RESET | 32, tidak terhubung (-1) |

Di Fritzing, gambar ESP32-CAM dan kamera OV2640 sebagai satu blok onboard; tidak perlu menggambar jalur DVP/SCCB kamera.

Catatan: pin di atas adalah mapping final untuk Fritzing; cek ulang datasheet board dan modul sebelum wiring. Jangan hubungkan relay 220 V tanpa inspeksi dosen/asisten. Mode offline memakai LittleFS di flash internal; tidak ada modul SD card pada tahap ini.

### 4.3 Catu Daya

Mode utama: stopkontak 220 V -> adaptor USB 5V 2A -> port USB shield ESP32-CAM-MB (umumnya Micro-USB; cek unit). Adaptor mengubah listrik dinding menjadi 5 V DC yang aman untuk board; tidak ada sambungan 220 V langsung ke rangkaian. ESP32-CAM, kamera OV2640, dan WiFi dapat menarik lebih dari 300 mA saat puncak; adaptor 5V 2A dan kabel pendek yang baik diperlukan agar board tidak reset. Shield MB dipakai untuk upload firmware; untuk pemakaian di casing, board dapat diberi daya lewat port USB shield atau pin 5V/GND. Adaptor masuk BOM wajib (Rp23.000) karena lab tidak menjamin menyediakan adaptor.

Mode alternatif: baterai Li-ion dengan modul TP4056 berproteksi, holder baterai, dan sakelar. Paket ini opsional (Rp30.000), dipakai untuk daya portabel saat demo atau bila stopkontak tidak tersedia. Baterai diisi melalui USB 5 V. Karena TP4056 mengeluarkan tegangan baterai sekitar 3,7 V, ESP32-CAM memerlukan modul boost 5 V atau power bank 5 V; paket Rp30.000 di RAB belum termasuk boost. Wajib memakai baterai berproteksi dan modul TP4056 yang memiliki proteksi; letakkan di dalam casing dengan ventilasi yang baik. Jangan memakai baterai tanpa modul pengisian berproteksi.

Pengukuran: arus diukur pada mode aktif dan deep sleep untuk menghitung perkiraan umur baterai. Bila memakai adaptor USB, ukur daya masuk perangkat dengan USB power meter atau multimeter.

## 5. Spesifikasi Komponen

Board ESP32-CAM: Board utama berupa ESP32-CAM (ESP32-S, dual-core 32-bit, 520 KB SRAM, 4 MB PSRAM, flash 4 MB) dengan kamera OV2640 onboard, flash LED, slot microSD yang tidak dipakai, dan shield downloader ESP32-CAM-MB (CH340) untuk upload lewat USB. Board berjalan pada logika 3,3 V dan mendukung WiFi 2.4 GHz serta mode hemat daya. Banyak GPIO dipakai kamera, PSRAM, flash, dan UART0 shield; karena itu 2 tombol, LED, dan PIR opsional memakai PCF8574. Pemrosesan face recognition dan passive liveness dilakukan di server lokal kampus.

Sensor Sidik Jari — R307/AS608: Sensor sidik jari optik dengan antarmuka UART TTL (3,3 V/5 V), kapasitas template umumnya 100–1000 tergantung varian. Pastikan varian memiliki kapasitas minimal 200 slot dan konektor yang sesuai. Sensor ini cukup untuk prototipe dan demo, tetapi lebih rentan terhadap spoofing dibanding sensor kapasitif; karena itu verifikasi wajah dan passive liveness tetap dipakai.

Penyimpanan Offline — LittleFS Internal (Tanpa SD Card): ESP32-CAM memakai flash internal 4 MB; sebagian dipakai firmware kamera dan WiFi, sisanya direncanakan untuk partisi LittleFS sekitar 1–1,5 MB. Satu event sekitar 200–500 byte; dengan overhead filesystem, 1 MB cukup untuk sekitar 1.700–2.600 event, sehingga 1–1,5 MB cukup untuk sekitar 1.700–3.900 event atau sekitar 17–39 hari pada 100 event per hari. PSRAM 4 MB dipakai untuk buffer frame kamera, bukan untuk LittleFS. Mode ini tidak menyimpan foto wajah dan tidak menyimpan template sidik jari; template tetap di AS608. Antrean dibaca dan dikirim per batch agar RAM tidak penuh. Ukuran partisi final dicek setelah ukuran firmware final diketahui.

Kamera — OV2640 Onboard: Kamera 2 MP sudah terpasang dan tersambung internal di board ESP32-CAM. Kamera memakai SCCB (GPIO internal 26/27) untuk konfigurasi dan parallel DVP 8-bit (XCLK, PCLK, VSYNC, HREF, D0–D7) untuk data video, ditambah PWDN; tidak ada kabel kamera eksternal dan tidak memakai SPI. Kamera hanya aktif saat proses absen (on-demand) untuk menghemat daya. Kualitas gambar sangat bergantung pada pencahayaan lobby; flash LED onboard dapat dipakai sebagai penerang tambahan. Pencocokan wajah dan passive liveness dijalankan di server.

Layar OLED — 0.96" SSD1306 (128x64, I2C): Layar kecil dan murah untuk menampilkan status, nama dosen, pesan fallback, dan error. Layar berbagi bus I2C (GPIO 15/13) dengan PCF8574 (0x20); alamat OLED biasanya 0x3C atau 0x3D dan tidak bentrok. Layar perlu diredupkan atau dimatikan saat siaga untuk mencegah burn-in.

PCF8574 — Ekspansi I/O I2C: Modul 8-bit I/O expander pada alamat 0x20 (A0/A1/A2 ke GND) untuk menambah pin di bus I2C yang sama dengan OLED. P0/P1 dipakai untuk tombol, P2 untuk LED indikator, P3 tidak dipakai, dan P4 untuk input PIR (opsional). Modul diberi daya 3,3 V dan memakai pull-up bus I2C.

Tombol Fisik (2 unit): Push button momentary (normally open) untuk MASUK dan KELUAR, terhubung ke PCF8574 P0 dan P1 (active-low ke GND, pull-up 10 kΩ ke 3,3 V) dengan debounce pada kode.

LED Indikator: LED dari kit lab dengan resistor 220 Ω, terhubung active-low ke PCF8574 P2 (anoda ke 3,3 V lewat 220 Ω, katoda ke P2). LED dapat dikendalikan dari dashboard sebagai aktuator jarak jauh dan indikator status. Flash LED onboard pada GPIO 4 dapat dipakai sebagai penerang wajah tambahan.

Adaptor USB 5V 2A: Adaptor dinding dengan keluaran USB 5V 2A untuk catu daya utama. Adaptor mengubah listrik dinding menjadi 5 V DC; board terhubung lewat port USB shield ESP32-CAM-MB dengan kabel yang sesuai (umumnya Micro-USB; cek unit), atau lewat pin 5V/GND. Pilih adaptor dan kabel berkualitas baik yang cukup untuk puncak arus ESP32-CAM, kamera, WiFi, sensor, dan OLED (lebih dari 300 mA saat puncak).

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
- perangkat: id perangkat, id gedung, jenis platform (ESP32-CAM), sumber daya (adaptor USB atau baterai), status online/offline, waktu sinkron terakhir, ukuran antrean offline, versi firmware.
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

Tahapan pengerjaan:

1. Verifikasi komponen lab (breadboard, jumper, resistor, push button, LED) dan siapkan paket ESP32-CAM OV2640 + shield MB; kunci daftar komponen di spreadsheet BOM.
2. Pengadaan komponen baru untuk 1 unit (paket ESP32-CAM OV2640 + shield MB, AS608, OLED 0.96", PCF8574, casing, perlengkapan rakit, adaptor USB 5V 2A) dan penyiapan server lokal.
3. Perakitan dan pengkabelan sesuai skema Fritzing, pemrograman firmware (termasuk antrean offline LittleFS), dan pengujian fungsi perangkat + ML + dashboard.
4. Evaluasi hasil uji, pengukuran dimensi fisik komponen dengan jangka sorong, desain/cetak casing di Blender, dan pengukuran arus.
5. Pemasangan unit yang sudah lolos uji di lobby Gedung A.

Daftar pengujian wajib sebelum finalisasi 1 unit:

- Uji pendaftaran dan verifikasi sidik jari R307/AS608, kapasitas slot, dan waktu scan.
- Uji jarak fokus dan sudut kamera OV2640 saat tangan dosen menempel di sensor sidik jari (termasuk kondisi cahaya lobby).
- Uji bus I2C bersama (OLED dan PCF8574), alamat I2C, tombol, dan LED.
- Uji kestabilan daya ESP32-CAM saat WiFi dan kamera aktif (puncak >300 mA) dan pastikan tidak ada reset atau brownout.
- Uji upload firmware dengan AS608 terpasang untuk memastikan GPIO 2 tidak mengganggu mode download.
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
| Kualitas gambar OV2640 rendah saat cahaya lobby kurang | Akurasi wajah dan liveness turun | Sesuaikan posisi/sudut kamera, gunakan flash LED onboard atau lampu LED putih 5V bila perlu, dan gunakan multi-frame voting |
| Kapasitas template R307/AS608 lebih kecil dari perkiraan | Slot tidak cukup untuk 50 dosen x 2 jari | Pilih varian minimal 200 slot; bila perlu daftarkan 1 jari per dosen atau ganti varian dengan kapasitas lebih besar |
| GPIO header ESP32-CAM terbatas (kamera dan PSRAM memakai banyak pin) | Tombol, LED, atau PIR tidak punya pin cukup | Gunakan PCF8574 untuk tombol/LED/PIR; jangan pakai microSD; hindari GPIO 0, 1, 3, 12, 16 |
| Daya tidak stabil saat kamera dan WiFi aktif | Board reset atau brownout, gambar gagal | Pakai adaptor 5V 2A, kabel pendek, kapasitor dekopling, uji arus puncak, dan jangan membebani regulator 3.3 V board berlebihan |
| Board tidak sesuai format.md (ESP32-S3 DevKit dari lab) | Pengadaan atau finalisasi bisa dikembalikan | Konfirmasi ke dosen/asisten; siapkan opsi kembali ke ESP32-S3 DevKit + modul OV2640 bila diwajibkan |
| Kebutuhan minimal dua sensor berbeda setelah LDR dihapus | Sidik jari dan kamera sama-sama biometrik; penilaian format bisa meminta sensor besaran lain | Konfirmasi ke dosen/asisten; siapkan opsi menambah sensor cahaya LDR + ADS1115 bila diwajibkan |
| Baterai Li-ion tanpa proteksi atau panas saat pengisian | Kerusakan perangkat atau risiko terbakar | Gunakan baterai berproteksi, TP4056 berproteksi, holder, sakelar, dan casing berventilasi; uji suhu saat pengisian |
| Casing terlalu panas atau kamera terhalang | Perangkat tidak stabil atau wajah tidak terbaca | Beri ventilasi, uji suhu dalam casing tertutup, dan atur posisi kamera sebelum finalisasi |
| Template sidik jari gagal dicadangkan ke server | Data sidik jari hilang jika sensor diganti | Daftarkan ulang di sensor; uji pencadangan template ke server saat prototipe |
| WiFi lobby lemah atau server mati | Data absensi tertunda | Reconnect otomatis, simpan event sebagai `pending` di LittleFS, unggah ulang saat koneksi pulih dengan `event_id` unik, dan tampilkan status offline di OLED |
| Mode offline tidak dapat menjalankan verifikasi wajah dan passive liveness | Absensi sementara hanya berbasis sidik jari dan lebih rentan titip absen | Simpan sebagai `pending`, tampilkan di dashboard untuk ditinjau admin; verifikasi wajah hanya berlaku untuk absensi online dan pendaftaran biometrik tetap online |
| Antrean LittleFS penuh atau waktu bergeser setelah listrik padam | Event baru tertolak atau waktu absensi tidak akurat | Batasi ukuran antrean, beri peringatan dini, sinkronkan waktu saat online, dan tandai waktu tidak pasti; RTC ditunda ke tahap lanjutan |

## 9. Daftar Harga & Tautan Pembelian (BOM & RAB)

Rincian daftar komponen, jumlah untuk 1 gedung, kolom harga satuan, subtotal, tautan toko/marketplace, dan tanggal pengecekan dikelola secara terpisah agar mudah diperbarui sesuai harga pasar saat pengajuan dana:

[Tautan Spreadsheet BOM & RAB: BOM & RAB - Sistem Absensi Dosen IoT](./rab_v2.md)

(Harga di `rab_v2.md` masih berupa estimasi, kecuali AS608 (Rp180.000) dan paket ESP32-CAM OV2640 + shield MB (Rp31.700) yang memakai tautan toko yang diberikan. Sebelum pengadaan, ganti tautan pencarian komponen lain dengan tautan produk final dan cek harga terbaru, ongkos kirim, serta ketersediaan stok. Estimasi total mode adaptor USB saat ini sekitar Rp351.700 termasuk ongkos kirim, di bawah batas Rp400.000 dengan sisa Rp48.300. Paket baterai alternatif menambah Rp30.000; mode adaptor + baterai menjadi sekitar Rp381.700 (belum termasuk boost 5V). Mode offline memakai LittleFS internal, sehingga tidak menambah komponen atau biaya.)

## Lampiran: Referensi Teknis

- Datasheet board ESP32-CAM (pinout kompatibel AI-Thinker; ESP32-S + OV2640 onboard)
- Datasheet modul sensor sidik jari R307/AS608
- Datasheet modul kamera OV2640
- Datasheet layar OLED 0.96" SSD1306
- Datasheet PCF8574
