# RAB & Ringkasan Anggaran — Sistem Absensi Dosen IoT

## Informasi Proyek

| Item | Keterangan |
| --- | --- |
| Nama Proyek | Sistem Absensi Dosen IoT + Face Recognition |
| Konfigurasi | Kombinasi 1 — ESP32-S3 DevKit + R307/AS608 + OV2640 + OLED 0.96" |
| Jumlah Lokasi | 1 Gedung - Lobby A |
| Target Dosen | ±50 Dosen |
| Tanggal Draft | Desember 2026 |
| Tautan Proposal | https://docs.google.com/document/d/14YLsdiokSve5xgM9u2Fc_znFxYDpHn55g4gwJj7BGnI/edit |

## Ringkasan Anggaran

| Item | Subtotal (Rp) |
| --- | ---: |
| Komponen wajib (BOM di bawah) | Rp408.000 |
| Estimasi ongkos kirim | Rp20.000 |
| **Total estimasi anggaran** | **Rp428.000** |
| Batas anggaran komponen baru | Rp400.000 |
| Kelebihan anggaran (di atas batas) | Rp28.000 |

Catatan: total wajib melewati batas Rp400.000 sebesar Rp28.000. Perlu potong biaya minimal Rp28.000 atau minta persetujuan sebelum pengadaan. Catu daya utama memakai adaptor USB-C 5V 2A. Paket baterai adalah alternatif opsional dan tidak dihitung dalam total wajib. Item opsional lain (PIR, buzzer, dan lampu) juga tidak dihitung.

## Catatan Pengadaan & Petunjuk Pengisian

- 1. Harga masih berupa estimasi, kecuali AS608 yang memakai harga Rp180.000 dari tautan toko yang diberikan. Sebelum pengadaan, cek harga terbaru, ongkos kirim, dan stok.
- 2. Tautan toko AS608 sudah memakai tautan produk. Tautan komponen lain masih berupa tautan pencarian marketplace; ganti dengan tautan produk final saat pengadaan.
- 3. Pengadaan dilakukan untuk 1 unit. Uji prototipe terlebih dahulu, lalu pasang di lokasi final (Lobby Gedung A).
- 4. Komponen dari kit lab (ESP32-S3 DevKit, breadboard, jumper, resistor, LDR, push button, LED, servo) tidak masuk anggaran.
- 5. Catu daya utama memakai adaptor USB-C 5V 2A ke stopkontak. Paket baterai (TP4056 + baterai Li-ion + holder + sakelar) adalah alternatif opsional.

---

## BOM Komponen Wajib — Kombinasi 1

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Board | ESP32-S3 DevKit + kabel USB-C | Board utama dari lab, WiFi 2.4 GHz, logika 3,3 V | Lab | Wajib | 1 | unit | Rp0 | Rp0 | - | Dari kit lab |
| 2 | Komponen Kit Lab | Breadboard, jumper, resistor, 2 push button, LED, LDR | Komponen kit lab untuk rangkaian, tombol, aktuator, dan sensor cahaya | Lab | Wajib | 1 | set | Rp0 | Rp0 | - | Dari kit lab |
| 3 | Biometrik | Sensor Sidik Jari AS608 (R307/AS608) | UART TTL 3,3V/5V, kapasitas minimal 200 slot, konektor sesuai modul | Baru | Wajib | 1 | unit | Rp180.000 | Rp180.000 | [Toko AS608](https://tk.tokopedia.com/ZSGTbhBUe/) | Harga AS608 Rp180.000 sesuai tautan toko; cek varian dan kapasitas |
| 4 | Kamera | Modul Kamera OV2640 | Kamera 2 MP, modul sesuai ESP32-S3, kabel/antarmuka sesuai modul | Baru | Wajib | 1 | unit | Rp120.000 | Rp120.000 | [Cari OV2640](https://www.tokopedia.com/search?st=product&q=modul%20kamera%20ov2640) | Estimasi PLAN; cek lensa dan konektor |
| 5 | Display | Modul OLED 0.96" SSD1306 | 128x64, I2C, 4-pin | Baru | Wajib | 1 | unit | Rp25.000 | Rp25.000 | [Cari OLED 0.96 SSD1306](https://www.tokopedia.com/search?st=product&q=oled%200.96%20ssd1306%20i2c) | Harga di kisaran bawah PLAN; cek stok |
| 6 | Mekanik | Casing 3D Print/Plastik | Casing pelindung perangkat; ukuran final mengikuti hasil ukur komponen | Baru | Wajib | 1 | unit | Rp40.000 | Rp40.000 | [Cari jasa cetak 3D](https://www.tokopedia.com/search?st=product&q=jasa%20cetak%203d%20print) | Ukuran final mengikuti hasil ukur komponen |
| 7 | Mekanik | Terminal Block | Terminal block untuk sambungan kabel di dalam casing | Baru | Wajib | 1 | pcs | Rp5.000 | Rp5.000 | [Cari terminal block](https://www.tokopedia.com/search?st=product&q=terminal%20block%20kecil) | Untuk sambungan kabel yang aman di dalam casing |
| 8 | Mekanik | Baut M2.5 | Paket baut M2.5 untuk mengunci board dan casing | Baru | Wajib | 1 | paket | Rp5.000 | Rp5.000 | [Cari baut M2.5](https://www.tokopedia.com/search?st=product&q=baut%20m2.5) | Untuk mengunci board, standoff, dan casing |
| 9 | Perakitan | Kabel Penghubung | Kabel jumper tambahan dan kabel penghubung di dalam casing | Baru | Wajib | 1 | paket | Rp4.000 | Rp4.000 | [Cari kabel penghubung](https://www.tokopedia.com/search?st=product&q=kabel%20jumper%20penghubung) | Panjang kabel secukupnya untuk perakitan |
| 10 | Perakitan | Konektor | Konektor jumper/Dupont dan konektor sambungan | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari konektor jumper](https://www.tokopedia.com/search?st=product&q=konektor%20jumper%20dupont) | Untuk sambungan kabel yang rapi |
| 11 | Perakitan | Standoff | Standoff untuk menopang dan mengunci board di dalam casing | Baru | Wajib | 1 | set | Rp2.000 | Rp2.000 | [Cari standoff](https://www.tokopedia.com/search?st=product&q=standoff%20set) | Untuk menopang board di dalam casing |
| 12 | Perakitan | Heatshrink | Selongsong heatshrink untuk melindungi sambungan kabel | Baru | Wajib | 1 | paket | Rp2.000 | Rp2.000 | [Cari heatshrink](https://www.tokopedia.com/search?st=product&q=heatshrink%20kabel) | Untuk melindungi sambungan kabel |
| 13 | Daya | Adaptor USB-C 5V 2A | Adaptor dinding USB-C 5V 2A; kabel USB-C memakai kit lab | Baru | Wajib | 1 | unit | Rp23.000 | Rp23.000 | [Adaptor USB-C 5V 2A](https://www.tokopedia.com/online-cpgga/charger-5v-2a-power-adaptor-tambah-usb-type-c-micro-kabel-untuk-cctv-ip-kamera-phone-charging-1729617299897943843) | Catu daya utama dari stopkontak; harga mengacu RAB v2 sebelumnya |

**Subtotal Komponen Wajib : Rp408.000**
**Estimasi Ongkos Kirim : Rp20.000**
**Total Estimasi Anggaran : Rp428.000**

---

## BOM Komponen Opsional (Tidak Dihitung dalam Total Wajib)

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Sumber | Wajib/Opsional | Qty | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Status / Catatan |
| --- | --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- | --- |
| 1 | Hemat Daya | Sensor PIR | Sensor gerak untuk wake source dari deep sleep | Baru | Opsional | 1 | unit | Rp20.000 | Rp20.000 | [Cari sensor PIR](https://www.tokopedia.com/search?st=product&q=sensor%20pir%20hc-sr501) | Tidak wajib untuk demo |
| 2 | Daya (Alternatif) | Paket Baterai: TP4056 + Baterai Li-ion + Holder + Sakelar | Modul charger TP4056 berproteksi, baterai Li-ion berproteksi, holder, sakelar; diisi lewat USB 5V | Baru | Opsional | 1 | set | Rp30.000 | Rp30.000 | [Cari paket baterai](https://www.tokopedia.com/search?st=product&q=tp4056%20baterai%20li-ion%20holder%20sakelar) | Alternatif sumber daya; tidak wajib |
| 3 | Pencahayaan | Lampu LED Putih 5V | Modul LED putih kecil untuk penerang wajah | Baru | Opsional | 1 | pcs | Rp10.000 | Rp10.000 | [Cari lampu LED 5V](https://www.tokopedia.com/search?st=product&q=lampu%20led%20putih%205v%20kecil) | Hanya jika pencahayaan lobby kurang |
| 4 | Indikator Suara | Buzzer Aktif + Driver NPN | Buzzer aktif 3,3V/5V, transistor NPN S8050/2N2222, resistor basis ~1 kΩ | Baru | Opsional | 1 | set | Rp10.000 | Rp10.000 | [Cari buzzer aktif](https://www.tokopedia.com/search?st=product&q=buzzer%20aktif%203.3v%205v) | OLED sudah menampilkan status; LED kit lab menjadi indikator utama |

**Subtotal Komponen Opsional : Rp70.000**

Catatan mode daya:

- Mode utama (adaptor USB-C): total wajib Rp428.000 termasuk ongkos kirim.
- Mode adaptor + baterai: total dengan adaptor Rp428.000 + paket baterai Rp30.000 = Rp458.000.
- Mode baterai sebagai pengganti adaptor: komponen wajib tanpa adaptor Rp385.000 + paket baterai Rp30.000 + ongkos kirim Rp20.000 = Rp435.000.
- Bila semua item opsional (PIR + baterai + lampu + buzzer) dibeli: total menjadi sekitar Rp498.000 termasuk ongkos kirim.

Semua mode di atas masih melewati batas Rp400.000. Beli item opsional hanya jika anggaran disetujui atau ada komponen yang tidak perlu.
