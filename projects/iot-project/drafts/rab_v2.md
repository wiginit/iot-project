# RAB & Ringkasan Anggaran — Sistem Absensi Dosen IoT

## Informasi Proyek

| Item | Keterangan |
| --- | --- |
| Nama Proyek | Sistem Absensi Dosen IoT + Face Recognition |
| Konfigurasi | ESP32-S3 DevKit (Lab) + ESP32-CAM OV2640 & shield ESP32-CAM-MB (modul kamera UART) + R307/AS608 + OLED 0.96" |
| Jumlah Lokasi | 1 Gedung - Lobby A |
| Target Dosen | ±50 Dosen |
| Tanggal Draft | Desember 2026 |
| Tautan Proposal | https://docs.google.com/document/d/14YLsdiokSve5xgM9u2Fc_znFxYDpHn55g4gwJj7BGnI/edit |

## Ringkasan Anggaran

| Item | Subtotal (Rp) |
| --- | ---: |
| Komponen wajib (BOM di bawah) | Rp296.700 |
| Estimasi ongkos kirim | Rp20.000 |
| **Total estimasi anggaran** | **Rp316.700** |
| Batas anggaran komponen baru | Rp400.000 |
| Sisa anggaran (di bawah batas) | Rp83.300 |

Catatan: total wajib Rp316.700 sudah termasuk ongkos kirim dan berada di bawah batas Rp400.000 dengan sisa Rp83.300. Catu daya utama memakai casan/adaptor USB Type-C 5V 2A yang sudah tersedia di lab (Rp0). Paket baterai opsional tidak dihitung dalam total wajib.

## Catatan Pengadaan & Petunjuk Pengisian

- 1. Harga masih berupa estimasi, kecuali AS608 (Rp180.000) dan paket ESP32-CAM OV2640 + shield MB (Rp31.700) yang memakai harga dari tautan toko yang diberikan. Sebelum pengadaan, cek harga terbaru, ongkos kirim, dan stok.
- 2. Tautan produk sudah dipakai untuk AS608 dan paket ESP32-CAM. Tautan komponen lain masih berupa tautan pencarian marketplace; ganti dengan tautan produk final saat pengadaan.
- 3. Pengadaan dilakukan untuk 1 unit. Uji prototipe terlebih dahulu, lalu pasang di lokasi final (Lobby Gedung A).
- 4. Komponen dari kit lab (ESP32-S3 DevKit, casan/adaptor USB Type-C 5V 2A, breadboard, kabel jumper, resistor, push button, LED) tidak masuk anggaran. Modul kamera memakai paket ESP32-CAM baru sebagai kamera UART.
- 5. Catu daya utama memakai adaptor USB 5V 2A ke stopkontak untuk ESP32-S3, ESP32-CAM, dan AS608. Paket baterai (TP4056 + baterai Li-ion + holder + sakelar) adalah alternatif opsional dan memerlukan modul boost 5V atau power bank 5V. PCF8574, LDR, dan buzzer tidak dipakai pada tahap ini.

---

## BOM Komponen Wajib — ESP32-S3 DevKit + ESP32-CAM OV2640

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Board Utama | ESP32-S3 DevKit | Board utama mikrokontroler WiFi, USB native, GPIO lengkap | Lab | Wajib | 1 | unit | Rp0 | Rp0 | - | Dari lab (sudah tersedia); sesuai format |
| 2 | Modul Kamera UART | ESP32-CAM + Kamera OV2640 + Shield Downloader ESP32-CAM-MB | ESP32-CAM kompatibel AI-Thinker, OV2640 onboard, PSRAM 4 MB, flash 4 MB, flash LED; termasuk shield MB (CH340) | Baru | Wajib | 1 | unit | Rp31.700 | Rp31.700 | [Paket ESP32-CAM OV2640 + Shield MB](https://tk.tokopedia.com/ZSGwRHySy/) | Difungsikan sebagai modul kamera UART (WiFi dimatikan); kamera sudah terhubung internal |
| 3 | Komponen Kit Lab | Breadboard, jumper, resistor, 2 push button, LED | Komponen kit lab untuk rangkaian, tombol, dan aktuator | Lab | Wajib | 1 | set | Rp0 | Rp0 | - | Dari kit lab; terhubung langsung ke GPIO ESP32-S3 (tanpa PCF8574) |
| 4 | Biometrik | Sensor Sidik Jari AS608 (R307/AS608) | UART TTL 3,3V/5V, kapasitas minimal 200 slot, konektor sesuai modul | Baru | Wajib | 1 | unit | Rp180.000 | Rp180.000 | [Toko AS608](https://tk.tokopedia.com/ZSGTbhBUe/) | Harga AS608 Rp180.000 sesuai tautan toko; cek tegangan TX 3,3 V sebelum ke GPIO 18 |
| 5 | Display | Modul OLED 0.96" SSD1306 | 128x64, I2C, 4-pin, alamat 0x3C/0x3D | Baru | Wajib | 1 | unit | Rp25.000 | Rp25.000 | [Cari OLED 0.96 SSD1306](https://www.tokopedia.com/search?st=product&q=oled%200.96%20ssd1306%20i2c) | Harga di kisaran bawah PLAN; terhubung langsung ke I2C ESP32-S3 (GPIO 8/9) |
| 6 | Mekanik | Casing 3D Print/Plastik | Casing pelindung perangkat; ukuran final mengikuti hasil ukur 2 board + komponen | Baru | Wajib | 1 | unit | Rp40.000 | Rp40.000 | [Cari jasa cetak 3D](https://www.tokopedia.com/search?st=product&q=jasa%20cetak%203d%20print) | Ukuran final mengikuti hasil ukur komponen |
| 7 | Mekanik | Terminal Block | Terminal block untuk sambungan kabel di dalam casing | Baru | Wajib | 1 | pcs | Rp5.000 | Rp5.000 | [Cari terminal block](https://www.tokopedia.com/search?st=product&q=terminal%20block%20kecil) | Untuk sambungan kabel yang aman di dalam casing |
| 8 | Mekanik | Baut M2.5 | Paket baut M2.5 untuk mengunci board dan casing | Baru | Wajib | 1 | paket | Rp5.000 | Rp5.000 | [Cari baut M2.5](https://www.tokopedia.com/search?st=product&q=baut%20m2.5) | Untuk mengunci board, standoff, dan casing |
| 9 | Perakitan | Kabel Penghubung | Kabel jumper tambahan dan kabel penghubung di dalam casing | Baru | Wajib | 1 | paket | Rp4.000 | Rp4.000 | [Cari kabel penghubung](https://www.tokopedia.com/search?st=product&q=kabel%20jumper%20penghubung) | Panjang kabel secukupnya untuk perakitan |
| 10 | Perakitan | Konektor | Konektor jumper/Dupont dan konektor sambungan | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari konektor jumper](https://www.tokopedia.com/search?st=product&q=konektor%20jumper%20dupont) | Untuk sambungan kabel yang rapi |
| 11 | Perakitan | Standoff | Standoff untuk menopang dan mengunci board di dalam casing | Baru | Wajib | 1 | set | Rp2.000 | Rp2.000 | [Cari standoff](https://www.tokopedia.com/search?st=product&q=standoff%20set) | Untuk menopang kedua board di dalam casing |
| 12 | Perakitan | Heatshrink | Selongsong heatshrink untuk melindungi sambungan kabel | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari heatshrink](https://www.tokopedia.com/search?st=product&q=heatshrink%20kabel) | Untuk melindungi sambungan kabel |
| 13 | Daya | Adaptor USB Type-C 5V 2A | Casan USB Type-C 5V 2A untuk mencatu ESP32-S3, ESP32-CAM, dan AS608 | Lab | Wajib | 1 | unit | Rp0 | Rp0 | [Adaptor USB 5V 2A](https://www.tokopedia.com/online-cpgga/charger-5v-2a-power-adaptor-tambah-usb-type-c-micro-kabel-untuk-cctv-ip-kamera-phone-charging-1729617299897943843) | Casan usb type-c biasa, bisa menggunakan dari lab (sudah tersedia); Catu daya utama dari stopkontak; mencatu beban puncak WiFi + kamera + sensor |

**Subtotal Komponen Wajib : Rp296.700**
**Estimasi Ongkos Kirim : Rp20.000**
**Total Estimasi Anggaran : Rp316.700**

---

## BOM Komponen Opsional (Tidak Dihitung dalam Total Wajib)

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Daya (Alternatif) | Paket Baterai: TP4056 + Baterai Li-ion + Holder + Sakelar | Modul charger TP4056 berproteksi, baterai Li-ion berproteksi, holder, sakelar; diisi lewat USB 5V | Baru | Opsional | 1 | set | Rp30.000 | Rp30.000 | [Cari paket baterai](https://www.tokopedia.com/search?st=product&q=tp4056%20baterai%20li-ion%20holder%20sakelar) | Alternatif sumber daya; perlu modul boost 5V atau power bank 5V (belum termasuk harga paket) |

**Subtotal Komponen Opsional : Rp30.000**

Catatan mode daya:

- Mode utama (adaptor USB lab): total wajib Rp316.700 termasuk ongkos kirim, di bawah batas Rp400.000 dengan sisa Rp83.300.
- Mode adaptor lab + baterai: total dengan adaptor lab Rp316.700 + paket baterai Rp30.000 = Rp346.700 (masih di bawah batas; belum termasuk modul boost 5V).
- Mode baterai sebagai pengganti adaptor: komponen wajib Rp296.700 + paket baterai Rp30.000 + ongkos kirim Rp20.000 = Rp346.700 (belum termasuk modul boost 5V).

Semua skenario di atas berada di bawah batas Rp400.000 (sebelum menghitung modul boost 5V jika memilih paket baterai). Beli paket baterai opsional hanya jika membutuhkan daya portabel saat demo.

---

## BOM Plan B — Raspberry Pi 4 / Pi 5 (Aset Kampus, Komponen Sama)

Jika memakai **Plan B** (Raspberry Pi 4/5 aset kampus menggantikan ESP32-S3 sebagai pengendali utama sekaligus server lokal), komponen yang dibeli tetap sama seperti Plan A (`Rp296.700` / `Rp316.700` termasuk ongkos kirim). Pinjaman Pi kampus perlu membawa adaptor `5V 3A/5A` + microSD OS; untuk Plan A, casan USB Type-C `5V 2A` sudah tersedia di lab (`Rp0`).

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Single-Board Computer (Plan B) | Raspberry Pi 4 / Pi 5 | Unit pinjaman kampus lengkap dengan adaptor bawaan (`5V 3A` Pi 4 / `5V 5A` Pi 5) & microSD OS | Kampus | Wajib | 1 | unit | Rp0 | Rp0 | - | Aset kampus; matikan serial console `/dev/serial0` via `raspi-config` |
| 2 | Modul Kamera USB | ESP32-CAM + Kamera OV2640 + Shield Downloader ESP32-CAM-MB | ESP32-CAM kompatibel AI-Thinker, OV2640 onboard, shield MB (CH340) | Baru | Wajib | 1 | unit | Rp31.700 | Rp31.700 | [Paket ESP32-CAM OV2640 + Shield MB](https://tk.tokopedia.com/ZSGwRHySy/) | Dicolokkan langsung ke port USB Pi (`/dev/ttyUSB0`) |
| 3 | Komponen Kit Lab | Breadboard, jumper, resistor, 2 push button, LED | Komponen kit lab untuk rangkaian, tombol, dan aktuator | Lab | Wajib | 1 | set | Rp0 | Rp0 | - | Terhubung langsung ke GPIO Raspberry Pi (`GPIO 17, 27, 22`) |
| 4 | Biometrik | Sensor Sidik Jari AS608 (R307/AS608) | UART TTL 3,3V/5V, kapasitas minimal 200 slot, konektor sesuai modul | Baru | Wajib | 1 | unit | Rp180.000 | Rp180.000 | [Toko AS608](https://tk.tokopedia.com/ZSGTbhBUe/) | Cek tegangan `TX` = 3,3 V sebelum ke `GPIO 15 (RXD)` Pi |
| 5 | Display | Modul OLED 0.96" SSD1306 | 128x64, I2C, 4-pin, alamat 0x3C/0x3D | Baru | Wajib | 1 | unit | Rp25.000 | Rp25.000 | [Cari OLED 0.96 SSD1306](https://www.tokopedia.com/search?st=product&q=oled%200.96%20ssd1306%20i2c) | Terhubung langsung ke I2C Pi (`GPIO 2` SDA / `GPIO 3` SCL) |
| 6 | Mekanik | Casing 3D Print/Plastik | Casing pelindung perangkat (ukuran disesuaikan dengan Pi + komponen) | Baru | Wajib | 1 | unit | Rp40.000 | Rp40.000 | [Cari jasa cetak 3D](https://www.tokopedia.com/search?st=product&q=jasa%20cetak%203d%20print) | Ukuran final mengikuti hasil ukur komponen |
| 7 | Mekanik | Terminal Block | Terminal block untuk sambungan kabel di dalam casing | Baru | Wajib | 1 | pcs | Rp5.000 | Rp5.000 | [Cari terminal block](https://www.tokopedia.com/search?st=product&q=terminal%20block%20kecil) | Untuk sambungan kabel yang aman di dalam casing |
| 8 | Mekanik | Baut M2.5 | Paket baut M2.5 untuk mengunci board dan casing | Baru | Wajib | 1 | paket | Rp5.000 | Rp5.000 | [Cari baut M2.5](https://www.tokopedia.com/search?st=product&q=baut%20m2.5) | Untuk mengunci board, standoff, dan casing |
| 9 | Perakitan | Kabel Penghubung | Kabel jumper tambahan dan kabel penghubung di dalam casing | Baru | Wajib | 1 | paket | Rp4.000 | Rp4.000 | [Cari kabel penghubung](https://www.tokopedia.com/search?st=product&q=kabel%20jumper%20penghubung) | Panjang kabel secukupnya untuk perakitan |
| 10 | Perakitan | Konektor | Konektor jumper/Dupont dan konektor sambungan | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari konektor jumper](https://www.tokopedia.com/search?st=product&q=konektor%20jumper%20dupont) | Untuk sambungan kabel yang rapi |
| 11 | Perakitan | Standoff | Standoff untuk menopang dan mengunci board di dalam casing | Baru | Wajib | 1 | set | Rp2.000 | Rp2.000 | [Cari standoff](https://www.tokopedia.com/search?st=product&q=standoff%20set) | Untuk menopang board di dalam casing |
| 12 | Perakitan | Heatshrink | Selongsong heatshrink untuk melindungi sambungan kabel | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari heatshrink](https://www.tokopedia.com/search?st=product&q=heatshrink%20kabel) | Untuk melindungi sambungan kabel |
| 13 | Daya (Plan A) | Adaptor USB Type-C 5V 2A | Casan USB Type-C 5V 2A (untuk Plan A ESP32-S3) | Lab | Opsional | 1 | unit | Rp0 | Rp0 | [Adaptor USB 5V 2A](https://www.tokopedia.com/online-cpgga/charger-5v-2a-power-adaptor-tambah-usb-type-c-micro-kabel-untuk-cctv-ip-kamera-phone-charging-1729617299897943843) | Sudah tersedia di lab untuk Plan A; untuk Plan B gunakan adaptor bawaan Pi (`5V 3A/5A`) |

**Subtotal Komponen Wajib Plan B : Rp296.700**
**Estimasi Ongkos Kirim : Rp20.000**
**Total Estimasi Anggaran Plan B : Rp316.700** *(sisa Rp83.300 di bawah batas Rp400.000)*
