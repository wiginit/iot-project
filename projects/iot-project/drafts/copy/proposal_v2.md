# Proposal Rancangan Sistem Absensi Dosen (IoT + Face Recognition)

Versi: Draft 1.0
Tanggal: Desember 2026
Status: Rancangan Teknis Dasar (Siap Uji Prototipe)
Daftar Komponen & Anggaran (Terpisah): BOM & RAB - Sistem Absensi Dosen IoT

## 1. Ringkasan Proyek & Ruang Lingkup

Sistem ini dirancang untuk absensi dosen di 2 gedung kampus (area lobby Gedung A dan Gedung B), masing-masing menggunakan 1 perangkat yang melayani absen masuk dan keluar sekaligus, dengan perkiraan jumlah sekitar 50 dosen. Verifikasi utama memakai sidik jari (sensor R503) yang dilanjutkan verifikasi wajah serta passive liveness. Absensi mencatat kehadiran per kedatangan ke kampus (jam datang dan jam pulang), bukan per jadwal mata kuliah.

Termasuk dalam tahap ini:

- 2 perangkat titik absen (SBC/MCU, sensor sidik jari R503, kamera, layar OLED 2.42", 2 tombol fisik, dan buzzer).
- Server lokal kampus (sementara dapat dijalankan di laptop) untuk REST API, database, serta pemrosesan face recognition dan passive liveness.
- Dashboard admin (web dashboard atau aplikasi mobile/APK, ditentukan pada tahap implementasi).

Ditunda ke tahap pengembangan lanjutan:

- Mode offline penuh dengan memori cadangan sidik jari dan RTC.
- Baterai/UPS cadangan saat listrik padam.
- Desain casing final (dibuat di Blender setelah dimensi komponen final diukur langsung).
- Lampu penerang wajah tambahan (tahap awal mengandalkan penyesuaian posisi pemasangan di lobby).
- Sinkronisasi jadwal dengan SIAKAD kampus dan aturan jam kerja/keterlambatan.

## 2. Aktor & Aturan Bisnis

### Aktor

| Aktor | Peran |
| --- | --- |
| Dosen | Melakukan absen masuk dan keluar di Gedung A atau Gedung B |
| Admin (Akademik/BAAK/Kepegawaian) | Mengelola data dosen, pendaftaran biometrik, hak akses, koreksi manual, dan ekspor laporan |
| Perangkat Gedung A & B | Membaca input tombol, sidik jari, foto/frame wajah, serta menampilkan status di OLED dan bunyi buzzer |
| Server Lokal Kampus | Menangani API, pencocokan wajah, passive liveness, penyimpanan database, dan penyajian data dashboard |

### Aturan operasional yang disepakati

- Bebas gedung: Dosen boleh absen masuk atau keluar di gedung mana saja.
- Jam hadir: Belum ada aturan jam kerja atau status telat pada tahap ini; sistem hanya mencatat waktu hadir dan pulang.
- Lupa absen keluar: Kolom absen keluar dibiarkan kosong.
- Izin, sakit, dan cuti: Konfirmasi tetap manual melalui chat ke admin akademik, lalu dicatat/diubah oleh admin melalui fitur edit manual di dashboard.
- Dosen tamu: Tidak termasuk dalam cakupan sistem.
- Dosen tidak aktif / resign: Admin dapat menghapus data dosen secara manual. Jika belum dihapus, sistem menampilkan notifikasi peringatan setelah dosen tidak aktif selama 2 bulan dengan opsi tindak lanjut (tetap simpan, nonaktifkan, atau hapus). Apabila notifikasi tetap diabaikan, data opsional dapat dihapus otomatis 3 bulan setelah notifikasi tersebut.
- Pencegahan scan ganda (anti-dobel): Scan ulang oleh dosen yang sama dalam rentang 4 menit diabaikan dan layar menampilkan keterangan bahwa absensi sudah tercatat.
- Timeout pemilihan awal: Jika tidak ada lanjutan scan dalam 15 detik setelah tombol ditekan, perangkat kembali ke layar siaga (standar praktis antrean).
- Target waktu proses: Kurang dari 30 detik per siklus absen.
- Laporan harian: Jam datang diambil dari scan MASUK pertama, jam pulang dari scan KELUAR terakhir. Jika terdapat KELUAR tanpa MASUK pada hari yang sama, data tetap dicatat dengan penanda agar diperiksa admin.
- Keamanan dan privasi: Telah dikoordinasikan dengan pihak kampus untuk kebutuhan proyek ini. Pemrosesan dan penyimpanan dilakukan di jaringan lokal kampus. Sebagai praktik baik, data wajah utama disimpan dalam bentuk vektor embedding (foto audit untuk mode fallback wajah-saja disarankan disimpan sementara maksimal 30 hari). Password default sensor R503 (0x00000000) digunakan selama prototipe dengan opsi penguncian pada tahap produksi.

## 3. Alur Teknis Sistem

### 3.1 Alur Normal (Sidik Jari + Wajah)

1. Dosen menekan tombol fisik MASUK atau KELUAR (sistem menyimpan tipe absen untuk sesi aktif).
2. Layar OLED meminta dosen menempelkan jari pada sensor R503 (Ring LED pada sensor memberi indikator status).
3. Sensor mencocokkan sidik jari secara lokal dan mengembalikan ID slot dosen.
4. Perangkat mengaktifkan kamera dan mengambil beberapa frame wajah.
5. Frame, ID dosen, ID perangkat (gedung), dan tipe absen dikirim ke server lokal kampus (atau diproses di perangkat apabila opsi edge Raspberry Pi diaktifkan).
6. Server melakukan verifikasi wajah 1:1 terhadap ID tersebut sekaligus pengecekan passive liveness.
7. Jika lolos, data absensi dicatat ke database, OLED menampilkan nama dosen serta waktu absen, dan buzzer berbunyi konfirmasi.

### 3.2 Alur Fallback (Sidik Jari Gagal 3 Kali)

Jika pembacaan sidik jari gagal 3 kali berturut-turut, sistem tetap mengingat tipe absen awal (MASUK atau KELUAR).

OLED menampilkan pilihan kepada dosen:

- Tekan tombol MASUK (1x) untuk beralih ke mode scan wajah saja (face-only).
- Tekan tombol KELUAR (1x) untuk mencoba ulang scan sidik jari.

Pada mode face-only, kamera mengambil beberapa frame untuk pencocokan 1:N terhadap seluruh data dosen terdaftar disertai passive liveness. Ambang kecocokan dibuat lebih ketat (termasuk pemeriksaan selisih skor antara kandidat teratas dan kedua) guna meminimalkan salah kenal.

Jika berhasil, absensi dicatat dengan penanda metode fallback di log untuk memudahkan audit. Jika gagal 3 kali berturut-turut pada mode face-only, OLED menampilkan pesan gagal dan mengarahkan dosen untuk menghubungi admin.

### 3.3 Passive Liveness

Anti-spoofing menggunakan passive liveness (menganalisis tanda keaslian dari frame tanpa meminta dosen berkedip atau menggerakkan mulut). Pendekatan ini dipilih karena waktu proses lebih cepat dan nyaman, sementara faktor verifikasi utama sudah didukung sidik jari.

### 3.4 Sinkronisasi Template Sidik Jari Antar Gedung

Sensor R503 mendukung penyimpanan template berukuran 768 byte serta perintah unggah/unduh template melalui UART. Rencana utama adalah mendaftarkan sidik jari sekali (minimal 3 kali scan per jari) lalu menyebarkan template ke kedua gedung melalui server dengan nomor slot seragam (contoh: nomor dosen x 2 + nomor jari; 50 dosen x 2 jari = 100 slot dari kapasitas 200 slot). Fungsi transfer template antar sensor ini akan diuji saat tahap prototipe; jika ditemukan kendala kompatibilitas, rencana cadangan adalah pendaftaran langsung di masing-masing sensor.

### 3.5 Alternatif Alur yang Sempat Dipertimbangkan

- Penentuan masuk/keluar otomatis oleh server tanpa tombol: Dicatat sebagai opsi alternatif, namun tidak dipilih agar konfirmasi di layar perangkat tetap jelas bagi dosen.
- Liveness aktif (tantangan acak seperti kedip 2x atau buka mulut): Lebih tahan terhadap video replay, namun tidak dijadikan default karena menambah durasi dan kompleksitas UX.

## 4. Arsitektur Hardware & Opsi Platform

### 4.1 Opsi Utama: Raspberry Pi (Pi 4 / Pi 5)

Opsi ini menjadi prioritas utama karena tersedia 3 unit Raspberry Pi milik kampus/dosen sehingga berpotensi menghemat biaya pengadaan board utama. Model pasti, kapasitas RAM, dan izin pemakaian jangka panjang perlu dikonfirmasi sebelum perakitan final.

Lokasi pemrosesan ML: Rencana utama tetap menjalankan face recognition dan passive liveness secara terpusat di server lokal kampus agar arsitektur konsisten dan perawatan lebih mudah. Apabila spesifikasi Raspberry Pi yang tersedia mencukupi, pemrosesan ML dan liveness juga berpeluang dijalankan langsung di perangkat (edge).

Keunggulan teknis: Header 40-pin GPIO (logika 3,3V) sangat lega, microSD OS memiliki slot terpisah sehingga layar OLED 2.42" dapat langsung berjalan pada mode SPI default tanpa modifikasi resistor maupun sharing bus, serta mendukung WiFi 2,4/5 GHz dan Ethernet LAN.

Catatan risiko tata kelola: Perlu kepastian izin pemakaian jangka panjang. Jika perangkat sewaktu-waktu tidak dapat digunakan atau ditarik kembali, sistem dapat dialihkan ke opsi pertimbangan XIAO ESP32-S3 Sense.

Perbedaan kebutuhan part antara Raspberry Pi 4 dan Pi 5:

| Part Pendukung | Jika Raspberry Pi 4 | Jika Raspberry Pi 5 |
| --- | --- | --- |
| Kamera & Kabel Flex CSI | Port CSI 15-pin (pitch 1,0 mm): Camera Module 3 (autofocus) / IMX219 / OV5647 + kabel ribbon 15-pin ke 15-pin | Port CSI/DSI 22-pin (pitch 0,5 mm): kamera sama, tetapi wajib kabel adaptor kamera 22-pin ke 15-pin (jangan tertukar kabel DSI display) |
| Alternatif Kamera | Kamera USB UVC 1080p (lebih tahan terhadap tekukan kabel dibanding flex) | Sama |
| Adaptor Daya | USB-C 5V 3A (15W) | USB-C 5V 5A (27W, USB-PD) |
| Pendingin | Heatsink aluminium + kipas kecil 5V | Active Cooler resmi Pi 5 (heatsink + kipas PWM 4-pin) |
| Kartu microSD | 32–64 GB kelas High Endurance / A2 | Sama |
| RTC (Persiapan Offline) | Belum tersedia onboard; perlu modul eksternal DS3231 (I2C) bila diperlukan | RTC sudah onboard; cukup menambahkan baterai RTC 2-pin JST bila diperlukan |
| Layout Casing (Blender) | Ukuran PCB 85 x 56 mm; posisi port Ethernet dan USB berbeda dari Pi 5 | Ukuran PCB 85 x 56 mm; posisi port Ethernet dan USB tertukar dibanding Pi 4 |

(Catatan tambahan: apabila unit yang tersedia ternyata Pi Zero 2 W, diperlukan kabel mini-CSI 22-pin ke 15-pin serta adaptor micro-USB 5V 2,5A, dan perangkat hanya berfungsi mengambil gambar untuk dikirim ke server kampus.)

Alokasi GPIO Raspberry Pi (Pi 4 & Pi 5, OLED mode SPI default tanpa solder):

| Komponen | Pin Modul | Pin Fisik Header 40-pin | BCM GPIO | Keterangan |
| --- | --- | --- | --- | --- |
| R503 Fingerprint | VCC / 3.3VT / GND | Pin 1 (3.3V) & GND | - | Logika 3,3V cocok langsung |
|  | RXD (dari Pi TX) | Pin 8 | GPIO 14 (TXD) | Matikan serial console OS |
|  | TXD (ke Pi RX) | Pin 10 | GPIO 15 (RXD) | Port UART (/dev/serial0 / UART0) |
| OLED 2.42" (SPI) | SCL / CLK | Pin 23 | GPIO 11 (SCLK) | Bus SPI0 terpisah dari slot microSD |
|  | SDA / MOSI | Pin 19 | GPIO 10 (MOSI) | Data SPI ke OLED |
|  | CS | Pin 24 | GPIO 8 (CE0) | Chip select |
|  | DC | Pin 22 | GPIO 25 | Data/Command |
|  | RES | Pin 18 | GPIO 24 | Reset |
| Tombol MASUK | Kaki 1 (kaki 2 ke GND) | Pin 11 | GPIO 17 | Internal pull-up + debounce software |
| Tombol KELUAR | Kaki 1 (kaki 2 ke GND) | Pin 13 | GPIO 27 | Internal pull-up + debounce software |
| Buzzer (via NPN) | Basis transistor | Pin 15 | GPIO 22 | Resistor basis sekitar 1 kΩ |
| Cadangan I2C / RTC | SDA / SCL | Pin 3 / Pin 5 | GPIO 2 / GPIO 3 | Kosong (siap DS3231 di Pi 4) |

### 4.2 Opsi Pertimbangan: Seeed Studio XIAO ESP32-S3 Sense

Disiapkan sebagai alternatif lengkap apabila unit Raspberry Pi tidak tersedia atau tidak dapat dipakai secara permanen.

Ringkasan board: Dimensi ringkas 21 x 17,8 x 15 mm dengan expansion board berisi kamera (OV5640 atau OV3660 fixed-focus tergantung stok; varian autofocus dijual terpisah), antena WiFi U.FL (WiFi 2,4 GHz saja), 2 heatsink bawaan, serta slot microSD onboard (hingga 32 GB FAT32). Semua pin kamera berada di jalur internal sehingga 11 pin header (D0–D10) bebas dari kamera. Pin GPIO41/42 tidak dipakai karena terhubung ke mikrofon onboard (memerlukan pemotongan jumper fisik J1–J2).

Daya dan suhu: Adaptor USB-C 5V 2A sudah mencukupi (estimasi arus puncak kamera sekitar 347 mA pada 5V). Batas kerja board adalah 65°C; pengujian streaming 1 jam menunjukkan suhu sekitar 53,5°C dengan dua heatsink vs 63,6°C tanpa heatsink. Karena kamera hanya dinyalakan saat absen (on-demand), pendinginan cukup mengandalkan heatsink bawaan dan ventilasi casing tanpa kipas (tetap diuji ulang di casing tertutup).

Pengolahan ML: Board ini tidak menjalankan face recognition secara lokal sehingga seluruh pemrosesan ML wajib berada di server lokal kampus.

Dua opsi pengkabelan menggunakan 1 modul OLED 2.42" SSD1309 (7-pin) yang sama:

Dengan menggunakan 1 jenis modul 7-pin (yang mendukung SPI maupun I2C lewat konfigurasi resistor), daftar pembelian dan ukuran casing tetap sama pada kedua opsi.

| Pin Header | GPIO | Opsi 1: OLED I2C (10/11 pin) | Opsi 2: OLED SPI Share SD (11/11 pin) |
| --- | --- | --- | --- |
| D0 | 1 | Tombol MASUK | OLED CS |
| D1 | 2 | Tombol KELUAR | OLED DC |
| D2 | 3 | Kosong (strapping pin) | Tombol KELUAR (strapping, perlu diuji) |
| D3 | 4 | Buzzer (via NPN) | OLED RES |
| D4 | 5 | OLED SDA | Buzzer (via NPN) |
| D5 | 6 | OLED SCL | Tombol MASUK |
| D6 | 43 | UART TX ke R503 (pesan boot) | UART TX ke R503 (pesan boot) |
| D7 | 44 | UART RX dari R503 | UART RX dari R503 |
| D8 | 7 | microSD SCK | microSD + OLED SCK |
| D9 | 8 | microSD MISO | microSD MISO |
| D10 | 9 | microSD MOSI | microSD + OLED MOSI |

(Catatan penting kedua opsi XIAO: pin CS microSD berada pada GPIO21 internal. Pada Opsi 1 (I2C), tidak ada sharing bus dengan SD dan tersedia pin cadangan serta jalur I2C untuk RTC nantinya, tetapi diperlukan solder ulang resistor SMD pada modul OLED serta pengecekan pin RES — bisa memakai rangkaian RC reset eksternal jika modul butuh pulsa reset saat nyala. Pada Opsi 2 (SPI), tidak diperlukan solder SMD dan refresh layar lebih cepat, namun semua 11 pin terpakai penuh, terdapat risiko konflik software antar library SD dan OLED, serta D2 strapping pin digunakan untuk tombol. Catatan tambahan: pesan debug boot selalu muncul pada D6/TX sehingga buzzer sengaja tidak ditempatkan di pin tersebut.)

### 4.3 Perbandingan Singkat Kedua Opsi Platform

| Aspek | Raspberry Pi 4 / Pi 5 (Utama) | XIAO ESP32-S3 Sense (Pertimbangan) |
| --- | --- | --- |
| Ketersediaan / biaya board | Hemat jika 3 unit milik kampus/dosen dapat dipinjam jangka panjang | Perlu pembelian baru 2 unit |
| Ketersediaan pin & OLED | Sangat lega (40-pin); OLED SPI langsung jalan tanpa solder | Terbatas (10–11/11 pin); opsi I2C butuh solder atau opsi SPI share bus |
| Lokasi pemrosesan ML | Default di server kampus; berpotensi di edge jika RAM/CPU memadai | Wajib di server lokal kampus |
| Konektivitas jaringan | WiFi 2,4/5 GHz dan Ethernet LAN | WiFi 2,4 GHz saja |
| Konsumsi daya & pendinginan | Lebih tinggi (15W/27W) dan butuh heatsink + kipas | Rendah (~0,5 A puncak) dan cukup heatsink pasif |
| Kompleksitas pemeliharaan | OS Linux (perlu jaga keamanan/risiko microSD korup saat listrik padam) | Firmware ringan |
| Risiko utama | Kepastian model, RAM, dan izin pakai unit; kecocokan kabel flex Pi 5 | Pin mepet, fokus kamera fixed-focus, suhu di casing tertutup |

## 5. Spesifikasi Komponen Bersama

Komponen berikut digunakan baik pada opsi Raspberry Pi maupun XIAO ESP32-S3 Sense:

Sensor Sidik Jari — R503: Sensor kapasitif UART TTL 3,3V, kapasitas 200 sidik jari (array 192x192 piksel, 508 dpi, area deteksi diameter 15 mm), arus kerja 20 mA (standby 2 µA), baud rate default 57600 (opsi 9600–115200), FAR < 0,001%, FRR < 1%, waktu scan < 0,2 detik, verifikasi < 0,3 detik, serta suhu kerja -20°C hingga 60°C. Dimensi fisik: diameter luar 28 mm, diameter dalam 23,5 mm, ulir M25 (lubang panel sekitar 25 mm), dan tinggi aman acuan desain 19 mm (ukur ulang saat barang diterima karena ada sumber yang mencatat 15,5 mm). Dilengkapi Ring LED (merah, biru, ungu) yang dikendalikan melalui UART sehingga menggantikan LED status tambahan. Pastikan memesan varian 3,3V, ulir M25, kapasitas 200, konektor 6-pin pitch 1,0 mm (SH1.0/MX1.0) — hindari varian 5V, M22, kapasitas 150, atau 1500. Pinout 6-pin: 1=3,3V, 2=GND, 3=TXD, 4=RXD, 5=WAKEUP (opsional, tidak dipakai karena polling UART), 6=3,3VT. (Catatan harga patokan luar negeri: Adafruit $39,95/unit; harga lokal dicatat di spreadsheet BOM.)

Layar OLED — 2.42" SSD1309 (128x64, modul 7-pin): Mendukung SPI (default) atau I2C melalui pengaturan resistor di PCB. Dimensi modul Waveshare sekitar 61,5 x 39,5 mm dengan area aktif 55 x 27,5 mm (modul generik dapat berbeda ukuran, wajib diukur sebelum desain akhir casing). Layar perlu diredupkan atau dimatikan saat siaga untuk mencegah burn-in. (Alasan pemilihan: dibanding OLED 3.12" SSD1322 yang hanya SPI dan tinggi aktifnya sekitar 19 mm, ukuran 2.42" lebih mudah terbaca dari jarak berdiri. Alternatif jika stok sulit: TFT LCD 2.8" ILI9341 SPI.)

Tombol Fisik (2 unit): Push button momentary panel mount (normally open) untuk MASUK dan KELUAR, menggunakan internal pull-up ke GND dan debounce pada kode.

Buzzer Aktif & Driver: Buzzer aktif dengan transistor NPN (misalnya S8050/2N2222) dan resistor basis sekitar 1 kΩ agar arus pin GPIO tetap aman.

Perlengkapan Perakitan & Casing: Kabel adaptor konektor 6-pin 1,0 mm ke Dupont/JST, kabel jumper/protoboard, standoff dan baut M2.5, serta casing cetak 3D (didesain di Blender dengan akses servis dari belakang agar aman di area lobby dan mempermudah akses USB/SD/ventilasi).

## 6. Perangkat Lunak, Data & Dashboard Admin

### 6.1 Server Lokal & Pipeline ML

Peran server: Menjalankan REST API, database, pencocokan wajah (1:1 dan 1:N), passive liveness, serta sinkronisasi waktu (NTP lokal). Untuk beban 2 perangkat dan ±50 dosen (pencarian vektor 1:N hanya membandingkan sekitar 50 embedding), CPU laptop/PC kampus yang layak sudah mencukupi tanpa GPU khusus.

Kandidat model (pilihan umum untuk diuji di prototipe): Model embedding wajah ringan berbasis CPU (misalnya keluarga InsightFace/ArcFace atau FaceNet dalam format ONNX Runtime) yang dipadukan dengan model passive anti-spoofing ringan (misalnya MiniFASNet/Silent-Face-Anti-Spoofing). Pilihan final dan ambang skor ditetapkan berdasarkan hasil pengujian wajah dosen asli.

### 6.2 Struktur Data Dasar (Tanpa Tabel Jadwal/Matkul)

- dosen: id, nama, NIP/NIDN, status aktif, waktu absen terakhir (last_seen_at), waktu notifikasi tidak aktif (inactive_notified_at).
- biometrik: id_dosen, nomor slot jari di R503, cadangan template sidik jari (768 byte, opsional untuk sinkron), vektor embedding wajah, serta waktu pendaftaran.
- gedung: id, nama gedung (A/B).
- perangkat: id perangkat, id gedung, jenis platform (Raspi/XIAO), status online/offline, waktu sinkron terakhir.
- log_absensi: id, id_dosen, id_perangkat, tanggal, waktu, tipe (MASUK/KELUAR), metode (fp+face / face-only), skor kecocokan wajah, skor liveness, path foto audit sementara (khusus fallback, opsional), penanda edit manual beserta catatan admin.
- admin_users: id, kredensial, hak akses admin, serta log perubahan manual.

### 6.3 Fitur Dasar Dashboard Admin

(Platform web dashboard atau aplikasi mobile/APK ditentukan pada tahap implementasi.)

- Manajemen data dosen (tambah, ubah, nonaktifkan, hapus) dan alur pendaftaran sidik jari (3x scan per jari) serta foto wajah.
- Pengaturan hak akses admin.
- Pemantauan log absensi dan koreksi manual (mengisi jam absen keluar kosong atau mencatat izin/sakit/cuti).
- Daftar peringatan dosen tidak aktif selama 2 bulan dengan pilihan tindakan admin (simpan, nonaktifkan, atau hapus; opsi hapus otomatis 3 bulan kemudian jika diabaikan).
- Rekap kehadiran harian/bulanan serta fitur cetak/ekspor laporan ke format PDF dan CSV.

## 7. Tahapan Kerja & Rencana Uji Prototipe

Agar anggaran tidak terbuang pada komponen yang kurang cocok, perakitan dilakukan bertahap dengan membangun dan menguji 1 unit prototipe terlebih dahulu sebelum melengkapi unit kedua.

Tahapan pengerjaan:

1. Verifikasi unit Raspberry Pi yang tersedia (model, RAM, jumlah siap pakai, dan izin pemakaian) serta penguncian daftar komponen di spreadsheet BOM.
2. Pengadaan komponen untuk 1 set uji coba (prototipe) dan penyiapan server lokal.
3. Perakitan, pemrograman, dan pengujian fungsi perangkat + ML + dashboard.
4. Evaluasi hasil uji, pengukuran dimensi fisik komponen dengan jangka sorong, dan desain casing di Blender.
5. Pengadaan/perakitan unit kedua serta pemasangan di lobby Gedung A dan Gedung B.

Daftar pengujian wajib sebelum finalisasi 2 unit:

- Uji unggah/unduh template R503 (768 byte) antar 2 sensor (memastikan sinkronisasi otomatis bisa berjalan).
- Uji jarak fokus dan sudut kamera saat tangan dosen menempel di sensor R503 (termasuk kondisi cahaya lobby).
- Uji akurasi dan latensi verifikasi wajah (1:1 dan 1:N fallback) serta passive liveness pada CPU server (dan uji edge bila memakai Pi).
- Uji total durasi satu siklus absen (target < 30 detik), anti-dobel 4 menit, timeout tombol 15 detik, dan alur gagal 3x.
- Uji suhu operasi perangkat di dalam casing tertutup pada penggunaan beruntun.
- (Khusus bila memakai opsi XIAO) Uji konflik bus SPI bersama microSD (Opsi 2) atau modifikasi solder I2C beserta pin RES (Opsi 1), dan uji kestabilan tombol pada D2 (strapping pin).

## 8. Daftar Risiko Utama & Mitigasi

| Risiko | Dampak | Mitigasi |
| --- | --- | --- |
| Status/spesifikasi Raspberry Pi belum pasti | Menentukan kebutuhan kabel flex, adaptor, pendingin, atau perlu beralih platform | Cek fisik 3 unit Pi dan izin pakai sejak awal; siapkan XIAO ESP32-S3 Sense sebagai cadangan |
| Kabel kamera Pi 5 tertukar atau salah varian R503/OLED | Komponen tidak terpasang atau rusak akibat beda tegangan | Pastikan SKU persis (R503 3,3V M25 200 slot; kabel CSI 22-to-15 khusus kamera untuk Pi 5) sebelum checkout |
| Kondisi cahaya lobby / backlight | Akurasi pengenalan wajah dan passive liveness turun | Sesuaikan posisi/sudut pemasangan di lobby; opsi tambah lampu LED putih 5V jika hasil uji kurang baik |
| Salah kenal pada mode fallback face-only (1:N) | Kesalahan pencatatan identitas dosen | Terapkan ambang skor ketat + selisih kandidat, penanda audit fallback, dan anjurkan daftar 2 jari |
| Transfer template R503 antar gedung gagal | Dosen perlu mendaftar sidik jari terpisah | Uji di prototipe; jika gagal, gunakan enrollment di masing-masing sensor dengan slot seragam |
| Kerusakan microSD pada Raspberry Pi saat listrik mati | Perangkat tidak mau booting | Gunakan kartu microSD kelas High Endurance dan siapkan image backup OS |

## 9. Daftar Harga & Tautan Pembelian (BOM & RAB)

Rincian daftar komponen, jumlah untuk 2 gedung, kolom harga satuan, subtotal otomatis, tautan toko/marketplace, dan tanggal pengecekan dikelola secara terpisah agar mudah diperbarui sesuai harga pasar saat pengajuan dana:

[Tautan Spreadsheet BOM & RAB: BOM & RAB - Sistem Absensi Dosen IoT](./rab_v2.md)

(Harga lokal Indonesia dan tautan pembelian diisi langsung di spreadsheet tersebut saat tahap pengajuan dana, disertai cadangan anggaran sekitar 10–15% untuk komponen pengganti/ongkos kirim.)

## Lampiran: Referensi Teknis Resmi (Opsi XIAO ESP32-S3 Sense)

- Datasheet Seeed Studio XIAO ESP32-S3 Series
- Skematik XIAO ESP32-S3 Sense V1.51
- Model 3D XIAO ESP32-S3 Sense (acuan casing Blender)