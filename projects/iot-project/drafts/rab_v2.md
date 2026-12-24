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
| Komponen wajib (BOM di bawah) | Rp319.700 |
| Estimasi ongkos kirim | Rp20.000 |
| **Total estimasi anggaran** | **Rp339.700** |
| Batas anggaran komponen baru | Rp400.000 |
| Sisa anggaran (di bawah batas) | Rp60.300 |

Catatan: total wajib Rp339.700 sudah termasuk ongkos kirim dan berada di bawah batas Rp400.000 dengan sisa Rp60.300. Catu daya utama memakai adaptor USB 5V 2A. Paket baterai opsional tidak dihitung dalam total wajib.

## Catatan Pengadaan & Petunjuk Pengisian

- 1. Harga masih berupa estimasi, kecuali AS608 (Rp180.000) dan paket ESP32-CAM OV2640 + shield MB (Rp31.700) yang memakai harga dari tautan toko yang diberikan. Sebelum pengadaan, cek harga terbaru, ongkos kirim, dan stok.
- 2. Tautan produk sudah dipakai untuk AS608 dan paket ESP32-CAM. Tautan komponen lain masih berupa tautan pencarian marketplace; ganti dengan tautan produk final saat pengadaan.
- 3. Pengadaan dilakukan untuk 1 unit. Uji prototipe terlebih dahulu, lalu pasang di lokasi final (Lobby Gedung A).
- 4. Komponen dari kit lab (ESP32-S3 DevKit, breadboard, kabel jumper, resistor, push button, LED) tidak masuk anggaran. Modul kamera memakai paket ESP32-CAM baru sebagai kamera UART.
- 5. Catu daya utama memakai adaptor USB 5V 2A ke stopkontak untuk ESP32-S3, ESP32-CAM, dan AS608. Paket baterai (TP4056 + baterai Li-ion + holder + sakelar) adalah alternatif opsional dan memerlukan modul boost 5V atau power bank 5V. PCF8574, LDR, dan buzzer tidak dipakai pada tahap ini.

---

## BOM Komponen Wajib — ESP32-S3 DevKit + ESP32-CAM OV2640

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Board Utama | ESP32-S3 DevKit | Board utama mikrokontroler WiFi, USB native, GPIO lengkap | Lab | Wajib | 1 | unit | Rp0 | Rp0 | - | Dari lab (sudah tersedia); sesuai `format.md` |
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
| 13 | Daya | Adaptor USB 5V 2A | Adaptor dinding USB 5V 2A untuk mencatu ESP32-S3, ESP32-CAM, dan AS608 | Baru | Wajib | 1 | unit | Rp23.000 | Rp23.000 | [Adaptor USB 5V 2A](https://www.tokopedia.com/online-cpgga/charger-5v-2a-power-adaptor-tambah-usb-type-c-micro-kabel-untuk-cctv-ip-kamera-phone-charging-1729617299897943843) | Catu daya utama dari stopkontak; mencatu beban puncak WiFi + kamera + sensor |

**Subtotal Komponen Wajib : Rp319.700**
**Estimasi Ongkos Kirim : Rp20.000**
**Total Estimasi Anggaran : Rp339.700**

---

## BOM Komponen Opsional (Tidak Dihitung dalam Total Wajib)

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Daya (Alternatif) | Paket Baterai: TP4056 + Baterai Li-ion + Holder + Sakelar | Modul charger TP4056 berproteksi, baterai Li-ion berproteksi, holder, sakelar; diisi lewat USB 5V | Baru | Opsional | 1 | set | Rp30.000 | Rp30.000 | [Cari paket baterai](https://www.tokopedia.com/search?st=product&q=tp4056%20baterai%20li-ion%20holder%20sakelar) | Alternatif sumber daya; perlu modul boost 5V atau power bank 5V (belum termasuk harga paket) |

**Subtotal Komponen Opsional : Rp30.000**

Catatan mode daya:

- Mode utama (adaptor USB): total wajib Rp339.700 termasuk ongkos kirim, di bawah batas Rp400.000 dengan sisa Rp60.300.
- Mode adaptor + baterai: total dengan adaptor Rp339.700 + paket baterai Rp30.000 = Rp369.700 (masih di bawah batas; belum termasuk modul boost 5V).
- Mode baterai sebagai pengganti adaptor: komponen wajib tanpa adaptor Rp296.700 + paket baterai Rp30.000 + ongkos kirim Rp20.000 = Rp346.700 (belum termasuk modul boost 5V).

Semua skenario di atas berada di bawah batas Rp400.000 (sebelum menghitung modul boost 5V jika memilih paket baterai). Beli paket baterai opsional hanya jika membutuhkan daya portabel saat demo.
