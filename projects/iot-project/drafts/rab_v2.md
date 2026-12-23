# RAB & Ringkasan Anggaran — Sistem Absensi Dosen IoT

## Informasi Proyek

| Item | Keterangan |
| --- | --- |
| Nama Proyek | Sistem Absensi Dosen IoT + Face Recognition |
| Konfigurasi | ESP32-CAM + OV2640 onboard + shield downloader ESP32-CAM-MB + R307/AS608 + OLED 0.96" + PCF8574 |
| Jumlah Lokasi | 1 Gedung - Lobby A |
| Target Dosen | ±50 Dosen |
| Tanggal Draft | Desember 2026 |
| Tautan Proposal | https://docs.google.com/document/d/14YLsdiokSve5xgM9u2Fc_znFxYDpHn55g4gwJj7BGnI/edit |

## Ringkasan Anggaran

| Item | Subtotal (Rp) |
| --- | ---: |
| Komponen wajib (BOM di bawah) | Rp331.700 |
| Estimasi ongkos kirim | Rp20.000 |
| **Total estimasi anggaran** | **Rp351.700** |
| Batas anggaran komponen baru | Rp400.000 |
| Sisa anggaran (di bawah batas) | Rp48.300 |

Catatan: total wajib Rp351.700 sudah termasuk ongkos kirim dan berada di bawah batas Rp400.000 dengan sisa Rp48.300. Catu daya utama memakai adaptor USB 5V 2A. Paket baterai dan item opsional lain (PIR dan lampu) tidak dihitung dalam total wajib.

## Catatan Pengadaan & Petunjuk Pengisian

- 1. Harga masih berupa estimasi, kecuali AS608 (Rp180.000) dan paket ESP32-CAM OV2640 + shield MB (Rp31.700) yang memakai harga dari tautan toko yang diberikan. Sebelum pengadaan, cek harga terbaru, ongkos kirim, dan stok.
- 2. Tautan produk sudah dipakai untuk AS608 dan paket ESP32-CAM. Tautan komponen lain masih berupa tautan pencarian marketplace; ganti dengan tautan produk final saat pengadaan.
- 3. Pengadaan dilakukan untuk 1 unit. Uji prototipe terlebih dahulu, lalu pasang di lokasi final (Lobby Gedung A).
- 4. Komponen dari kit lab (breadboard, kabel jumper, resistor, push button, LED) tidak masuk anggaran. Board dan kamera memakai paket ESP32-CAM baru.
- 5. Catu daya utama memakai adaptor USB 5V 2A ke stopkontak; kabel disesuaikan dengan port USB shield ESP32-CAM-MB (umumnya Micro-USB; cek unit). Paket baterai (TP4056 + baterai Li-ion + holder + sakelar) adalah alternatif opsional dan memerlukan modul boost 5V atau power bank 5V. LDR dan buzzer tidak dipakai pada tahap ini.

---

## BOM Komponen Wajib — ESP32-CAM OV2640

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Board & Kamera | ESP32-CAM + Kamera OV2640 + Shield Downloader ESP32-CAM-MB | ESP32-CAM kompatibel AI-Thinker, OV2640 onboard, PSRAM 4 MB, flash 4 MB, flash LED, slot microSD (tidak dipakai); termasuk shield MB dengan chip CH340 | Baru | Wajib | 1 | unit | Rp31.700 | Rp31.700 | [Paket ESP32-CAM OV2640 + Shield MB](https://tk.tokopedia.com/ZSGwRHySy/) | Harga sesuai tautan toko; kamera sudah terhubung internal, tidak perlu modul OV2640 terpisah; cek port USB shield |
| 2 | Komponen Kit Lab | Breadboard, jumper, resistor, 2 push button, LED | Komponen kit lab untuk rangkaian, tombol, dan aktuator | Lab | Wajib | 1 | set | Rp0 | Rp0 | - | Dari kit lab; tombol dan LED lewat PCF8574 |
| 3 | Biometrik | Sensor Sidik Jari AS608 (R307/AS608) | UART TTL 3,3V/5V, kapasitas minimal 200 slot, konektor sesuai modul | Baru | Wajib | 1 | unit | Rp180.000 | Rp180.000 | [Toko AS608](https://tk.tokopedia.com/ZSGTbhBUe/) | Harga AS608 Rp180.000 sesuai tautan toko; cek varian dan kapasitas |
| 4 | Display | Modul OLED 0.96" SSD1306 | 128x64, I2C, 4-pin, alamat 0x3C/0x3D | Baru | Wajib | 1 | unit | Rp25.000 | Rp25.000 | [Cari OLED 0.96 SSD1306](https://www.tokopedia.com/search?st=product&q=oled%200.96%20ssd1306%20i2c) | Harga di kisaran bawah PLAN; cek stok; berbagi bus I2C dengan PCF8574 |
| 5 | Ekspansi I/O | Modul PCF8574 I2C | I2C 8-bit I/O expander, 3.3 V, alamat 0x20 (A0/A1/A2 ke GND) | Baru | Wajib | 1 | unit | Rp12.000 | Rp12.000 | [Cari PCF8574](https://www.tokopedia.com/search?st=product&q=pcf8574%20i2c%20module) | Untuk 2 tombol, LED, dan PIR opsional karena GPIO header ESP32-CAM terbatas |
| 6 | Mekanik | Casing 3D Print/Plastik | Casing pelindung perangkat; ukuran final mengikuti hasil ukur komponen | Baru | Wajib | 1 | unit | Rp40.000 | Rp40.000 | [Cari jasa cetak 3D](https://www.tokopedia.com/search?st=product&q=jasa%20cetak%203d%20print) | Ukuran final mengikuti hasil ukur komponen |
| 7 | Mekanik | Terminal Block | Terminal block untuk sambungan kabel di dalam casing | Baru | Wajib | 1 | pcs | Rp5.000 | Rp5.000 | [Cari terminal block](https://www.tokopedia.com/search?st=product&q=terminal%20block%20kecil) | Untuk sambungan kabel yang aman di dalam casing |
| 8 | Mekanik | Baut M2.5 | Paket baut M2.5 untuk mengunci board dan casing | Baru | Wajib | 1 | paket | Rp5.000 | Rp5.000 | [Cari baut M2.5](https://www.tokopedia.com/search?st=product&q=baut%20m2.5) | Untuk mengunci board, standoff, dan casing |
| 9 | Perakitan | Kabel Penghubung | Kabel jumper tambahan dan kabel penghubung di dalam casing | Baru | Wajib | 1 | paket | Rp4.000 | Rp4.000 | [Cari kabel penghubung](https://www.tokopedia.com/search?st=product&q=kabel%20jumper%20penghubung) | Panjang kabel secukupnya untuk perakitan |
| 10 | Perakitan | Konektor | Konektor jumper/Dupont dan konektor sambungan | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari konektor jumper](https://www.tokopedia.com/search?st=product&q=konektor%20jumper%20dupont) | Untuk sambungan kabel yang rapi |
| 11 | Perakitan | Standoff | Standoff untuk menopang dan mengunci board di dalam casing | Baru | Wajib | 1 | set | Rp2.000 | Rp2.000 | [Cari standoff](https://www.tokopedia.com/search?st=product&q=standoff%20set) | Untuk menopang board di dalam casing |
| 12 | Perakitan | Heatshrink | Selongsong heatshrink untuk melindungi sambungan kabel | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari heatshrink](https://www.tokopedia.com/search?st=product&q=heatshrink%20kabel) | Untuk melindungi sambungan kabel |
| 13 | Daya | Adaptor USB 5V 2A | Adaptor dinding USB 5V 2A; kabel sesuai port USB shield ESP32-CAM-MB (umumnya Micro-USB; cek unit) | Baru | Wajib | 1 | unit | Rp23.000 | Rp23.000 | [Adaptor USB 5V 2A](https://www.tokopedia.com/online-cpgga/charger-5v-2a-power-adaptor-tambah-usb-type-c-micro-kabel-untuk-cctv-ip-kamera-phone-charging-1729617299897943843) | Catu daya utama dari stopkontak; ESP32-CAM + kamera + WiFi dapat menarik lebih dari 300 mA saat puncak |

**Subtotal Komponen Wajib : Rp331.700**
**Estimasi Ongkos Kirim : Rp20.000**
**Total Estimasi Anggaran : Rp351.700**

---

## BOM Komponen Opsional (Tidak Dihitung dalam Total Wajib)

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Hemat Daya | Sensor PIR | Sensor gerak untuk wake source dari deep sleep; terhubung ke PCF8574 P4; pastikan keluaran ≤3.3 V | Baru | Opsional | 1 | unit | Rp20.000 | Rp20.000 | [Cari sensor PIR](https://www.tokopedia.com/search?st=product&q=sensor%20pir%20hc-sr501) | Tidak wajib untuk demo |
| 2 | Daya (Alternatif) | Paket Baterai: TP4056 + Baterai Li-ion + Holder + Sakelar | Modul charger TP4056 berproteksi, baterai Li-ion berproteksi, holder, sakelar; diisi lewat USB 5V | Baru | Opsional | 1 | set | Rp30.000 | Rp30.000 | [Cari paket baterai](https://www.tokopedia.com/search?st=product&q=tp4056%20baterai%20li-ion%20holder%20sakelar) | Alternatif sumber daya; perlu modul boost 5V atau power bank 5V (belum termasuk harga paket) |
| 3 | Pencahayaan | Lampu LED Putih 5V | Modul LED putih kecil untuk penerang wajah | Baru | Opsional | 1 | pcs | Rp10.000 | Rp10.000 | [Cari lampu LED 5V](https://www.tokopedia.com/search?st=product&q=lampu%20led%20putih%205v%20kecil) | Hanya jika pencahayaan lobby kurang; flash LED onboard juga tersedia |

**Subtotal Komponen Opsional : Rp60.000**

Catatan mode daya:

- Mode utama (adaptor USB): total wajib Rp351.700 termasuk ongkos kirim, di bawah batas Rp400.000 dengan sisa Rp48.300.
- Mode adaptor + baterai: total dengan adaptor Rp351.700 + paket baterai Rp30.000 = Rp381.700 (masih di bawah batas; belum termasuk modul boost 5V).
- Mode baterai sebagai pengganti adaptor: komponen wajib tanpa adaptor Rp308.700 + paket baterai Rp30.000 + ongkos kirim Rp20.000 = Rp358.700 (belum termasuk modul boost 5V).
- Bila semua item opsional (PIR + baterai + lampu) dibeli: total menjadi sekitar Rp411.700 termasuk ongkos kirim (melewati batas Rp11.700; belum termasuk modul boost 5V).

Mode utama, mode adaptor + baterai, dan mode baterai pengganti adaptor berada di bawah batas Rp400.000. Semua item opsional melewati batas Rp11.700. Paket baterai Rp30.000 belum termasuk modul boost 5V atau power bank 5V yang diperlukan ESP32-CAM. Beli item opsional hanya jika anggaran disetujui atau ada komponen yang tidak perlu.
