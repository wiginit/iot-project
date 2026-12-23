# RAB & Ringkasan Anggaran — Sistem Absensi Dosen IoT

## Informasi Proyek

| Item | Keterangan |
| --- | --- |
| Nama Proyek | Sistem Absensi Dosen IoT + Face Recognition |
| Jumlah Lokasi | 2 Gedung - Lobby A & B |
| Target Dosen | ±50 Dosen |
| Tanggal Draft | Desember 2026 |
| Tautan Proposal | https://docs.google.com/document/d/14YLsdiokSve5xgM9u2Fc_znFxYDpHn55g4gwJj7BGnI/edit |

## Ringkasan Anggaran per Opsi Konfigurasi

| Opsi Konfigurasi | Subtotal Komponen Bersama (Wajib) | Subtotal Komponen Khusus (Wajib) | Subtotal Sebelum Cadangan | Cadangan Anggaran (15%) | Total Estimasi Anggaran (Rp) | Keterangan |
| --- | --- | --- | --- | --- | --- | --- |
| Opsi Utama A — Raspberry Pi 4 (Board pinjam/aset kampus) | Rp1.364.499 | Rp1.807.320 | Rp3.171.819 | Rp475.773 | Rp3.647.592 | Board Pi 4 menggunakan aset kampus/dosen (Rp0); hanya komponen pendukung wajib |
| Opsi Utama B — Raspberry Pi 5 (Board pinjam/aset kampus) | Rp1.364.499 | Rp2.132.010 | Rp3.496.509 | Rp524.476 | Rp4.020.985 | Board Pi 5 menggunakan aset kampus/dosen (Rp0); hanya komponen pendukung wajib |
| Opsi Alternatif — Seeed Studio XIAO ESP32-S3 Sense (Beli baru 2 unit) | Rp1.364.499 | Rp1.888.000 | Rp3.252.499 | Rp487.875 | Rp3.740.374 | Membeli 2 unit board XIAO ESP32-S3 Sense baru; ML dijalankan di server kampus |

## Catatan Pengadaan & Petunjuk Pengisian

- 1. Pengisian Manual: Harga satuan (Rp), link toko / marketplace, dan tanggal cek diisi secara manual di masing-masing tab BOM; angka pada tabel ringkasan ini akan terhitung otomatis (komponen Wajib).
- 2. Pengadaan Bertahap: Pengadaan disarankan bertahap (1 set prototipe terlebih dahulu sebelum pengadaan unit kedua).

---

## BOM Komponen Bersama — Sistem Absensi Dosen IoT

Komponen bersama yang digunakan oleh seluruh opsi konfigurasi (Raspberry Pi 4, Pi 5, maupun XIAO ESP32-S3).

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Wajib/Opsional | Qty (2 Gedung) | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Tanggal Cek | Status / Catatan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Biometrik | Sensor Sidik Jari R503 | Kapasitif, 3,3V TTL UART, ulir M25, 200 slot, konektor 6-pin 1,0 mm (SH1.0/MX1.0), Ring LED RGB | Wajib | 2 | unit | Rp396.005 | Rp792.010 | https://www.tokopedia.com/rajacell/r503-capasitive-finger-print-fingerprint-sensor-sidik-jari-kapasitif?extParam=ivf%3Dfalse%26keyword%3Dsensor+sidik+jari+r503%26search_id%3D20261222072927BCA82E41EE7B082F734N%26src%3Dsearch&t_id=1797924815344&t_st=1&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Pastikan bukan varian 5V/M22/150/1500. Referensi luar: Adafruit $39.95/unit |
| 2 | Kabel | Kabel Adaptor R503 | 6-pin pitch 1,0 mm (SH1.0/MX1.0) ke Dupont/JST | Wajib | 2 | pcs | Rp18.800 | Rp37.600 | https://www.tokopedia.com/pusathobi-152/kabel-usb-ke-dc-12v-konverter-adaptor-power-5v-ke-12v-1-2m-untuk-perangkat-lama-dan-power-bank-1731850146087994655?extParam=ivf%3Dfalse%26keyword%3Dkabel+adaptor+r503%26search_id%3D20261222075057FE73F687E5BC5212BY5E%26src%3Dsearch&t_id=1797925766151&t_st=2&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result | harus dicek lagi barangnya, apakah usb bisa langsung diubah ke dupont / jst? | Cek kecocokan pin konektor SKU R503 yang dibeli |
| 3 | Display | Modul OLED 2.42" SSD1309 | 128x64 monokrom, modul 7-pin (SPI default / bisa I2C via resistor) | Wajib | 2 | unit | Rp234.000 | Rp468.000 | https://www.tokopedia.com/grosirrinso-lusinan/oled-2-42-128x64-spi-i2c-iic-ssd1309-controller-display-module-7pin-or-4pin-1734365427123914371?extParam=ivf%3Dfalse%26keyword%3Dmodul+oled+2.42%22+ssd1309%26search_id%3D20261222074247C042F4DB68F234299NLQ%26src%3Dsearch&t_id=1797924815344&t_st=6&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Dimensi contoh Waveshare ~61,5 x 39,5 mm; ukur ulang sebelum desain casing |
| 4 | Input | Tombol Fisik Panel Mount | Push button momentary NO (12/16 mm) untuk MASUK & KELUAR | Wajib | 4 | pcs |  | Rp0 |  |  | 2 tombol per perangkat |
| 5 | Output | Active Buzzer | Buzzer aktif 3,3V atau 5V | Wajib | 2 | pcs |  | Rp0 |  |  | Indikator suara konfirmasi/gagal |
| 6 | Komponen Pasif | Driver Buzzer (NPN + Resistor) | Transistor NPN (S8050/2N2222) + resistor ~1 kOhm | Wajib | 1 | box | Rp66.889 | Rp66.889 | https://www.tokopedia.com/rajacell/paket-1-box-isi-200pcs-transistor-triode-tr-multipurpose-2n2222-s8050-kit-1?extParam=ivf%3Dfalse%26keyword%3Dtransistor+npn+%28s8050%2F2n2222%29%26search_id%3D202612220743421543843A4723ED3608KM%26src%3Dsearch&t_id=1797924815344&t_st=7&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Melindungi pin GPIO dari beban arus buzzer |
| 7 | Perakitan | Kabel & Perlengkapan Rakit | Jumper Dupont, protoboard/perfboard, konektor JST, heatshrink | Wajib | 2 | paket | - | Rp0 | https://www.tokopedia.com/cncstorebandung/connector-xh2-54-2p-pin-female-20cm-cable-jst-2-54mm-socket-con-stocko?extParam=ivf%3Dfalse%26keyword%3Dkonektor+jst%26search_id%3D20261222074926352FE25DAF686B37366S%26src%3Dsearch&t_id=1797925766151&t_st=1&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Prototipe & perakitan permanen |
| 8 | Mekanik | Standoff & Baut Mounting | Standoff kuningan/nilon & baut M2.5 (set campur) | Wajib | 2 | paket | - | Rp0 | - |  | Untuk pemasangan PCB di casing |
| 9 | Casing | Cetak 3D / Casing (Blender) | Filamen PLA/PETG atau jasa cetak 3D (akses belakang) | Wajib | 2 | unit |  | Rp0 |  |  | Ukuran final mengikuti hasil ukur part & board terpilih |
| 10 | Opsional | Lampu LED Putih Penerang Wajah 5V | Modul LED strip/ring kecil 5V | Opsional | 2 | pcs | - | Rp0 | - |  | Hanya jika pencahayaan lobby kurang memadai |
| 11 | Cadangan | Cadangan Sensor R503 | Sama seperti baris 1 (3,3V, M25, 200 slot) | Opsional | 1 | unit | Rp396.005 | Rp396.005 |  |  | Unit cadangan jika salah satu sensor bermasalah |

**Subtotal Komponen Wajib : Rp1.364.499**
**Subtotal Komponen Opsional : Rp396.005**
**Total Keseluruhan : Rp1.760.504**

---

## BOM Opsi Utama — Raspberry Pi 4 / Pi 5

Board Raspberry Pi menggunakan aset kampus/dosen (Qty 2, Harga Satuan Rp0); konfirmasi model & RAM terlebih dahulu.

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Berlaku Untuk | Wajib/Opsional | Qty (2 Gedung) | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Tanggal Cek | Status / Catatan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | SBC | Raspberry Pi (Aset Kampus/Dosen) | Milik kampus/dosen (3 unit tersedia, konfirmasi model & RAM) | Pi 4 & Pi 5 | Wajib | 2 | unit | Rp0 | Rp0 |  |  | Milik kampus/dosen (konfirmasi model & izin pakai); 1 unit sisa dapat jadi cadangan |
| 2 | Kamera | Kamera CSI Raspberry Pi | Pi Camera Module 3 (autofocus) / IMX219 / OV5647 | Pi 4 & Pi 5 | Wajib | 2 | unit | Rp225.505 | Rp451.010 | https://www.tokopedia.com/rajacell/waveshare-raspberry-pi-camera-module-g-5mp-1080p-ov5647-wide-angle?extParam=ivf%3Dfalse%26keyword%3Dpi+camera+module+3+ov5647%26search_id%3D2026122207581640008B9A5380FC270K6B%26src%3Dsearch&t_id=1797925766151&t_st=8&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Camera Module 3 disarankan karena autofocus; cek jarak fokus saat uji |
| 3 | Kabel Kamera | Kabel Ribbon CSI 15-pin ke 15-pin | Pitch 1,0 mm panjang sesuai casing (15-30 cm) | Pi 4 | Wajib | 2 | pcs | Rp6.790 | Rp13.580 | https://www.tokopedia.com/tokopuwei/raspberry-pi-camera-30cm-ribbon-ffc-line-15pin-flat-wire-cable-as76?extParam=ivf%3Dfalse%26keyword%3Dkabel+ribbon+csi+15-pin+ke+15-pin%26search_id%3D20261222075845352FE25DAF686B05EDAU%26src%3Dsearch&t_id=1797925766151&t_st=9&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Khusus Raspberry Pi 4 |
| 4 | Daya | Adaptor USB-C 5V 3A (15W) | Adaptor resmi/berkualitas stabil | Pi 4 | Wajib | 2 | unit | - | Rp0 | - |  | Khusus Raspberry Pi 4 |
| 5 | Pendingin | Heatsink + Kipas 5V (30 mm) | Paket heatsink aluminium + kipas kecil 5V | Pi 4 | Wajib | 2 | set | Rp4.365 | Rp8.730 | https://www.tokopedia.com/fyn/fan-kipas-8-8-exs-cpu-dc12v-amper-random-1734922564792649350?extParam=ivf%3Dfalse%26keyword%3Dheatsink+%2B+kipas+5v+%2830+mm%29%26search_id%3D202612220759189DE6D14FFF98061217VX%26src%3Dsearch&t_id=1797925766151&t_st=10&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Khusus Raspberry Pi 4 |
| 6 | Memori | microSD 32-64 GB High Endurance | Kelas High Endurance / A2 untuk OS & log | Pi 4 | Wajib | 2 | pcs | Rp667.000 | Rp1.334.000 | https://www.tokopedia.com/sandisk-indonesia/sandisk-max-endurance-microsdxc-32gb-100mb-s-for-cctv-ip-cam-1729858769994090466-1736265451659692002?extParam=ivf%3Dtrue%26keyword%3Dmicrosd+max+32+gb+%28fat32%29%26search_id%3D20261222075323FE73F687E5BC5207DC0S%26src%3Dsearch&t_id=1797925766151&t_st=4&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Disarankan High Endurance agar lebih tahan listrik mati mendadak |
| 7 | Kabel Kamera | Kabel Adaptor Kamera 22-pin ke 15-pin | Pitch 0,5 mm ke 1,0 mm khusus CSI KAMERA | Pi 5 | Wajib | 2 | pcs | Rp99.000 | Rp198.000 | https://www.tokopedia.com/grosirptkarsa/official-raspberry-pi-5-camera-cable-csi-display-dis-cable-22pin-to-15-pin-for-raspberry-pi-dis-screen-lcd-display-1731418328639506330?extParam=ivf%3Dfalse%26keyword%3Dkabel+adaptor+kamera+22-pin+ke+15-pin%26search_id%3D20261222080011BEED13602B9B0E0B7E65%26src%3Dsearch&t_id=1797925766151&t_st=11&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Khusus Raspberry Pi 5; JANGAN tertukar dengan kabel DSI layar |
| 8 | Daya | Adaptor USB-C 5V 5A (27W, USB-PD) | Adaptor 27W sesuai kebutuhan daya Pi 5 | Pi 5 | Wajib | 2 | unit | - | Rp0 | - |  | Khusus Raspberry Pi 5 |
| 9 | Pendingin | Active Cooler Resmi Pi 5 | Heatsink + kipas PWM 4-pin | Pi 5 | Wajib | 2 | unit | Rp74.500 | Rp149.000 | https://www.tokopedia.com/mechatron/heatsink-raspberry-pi-5-active-cooler-heat-sinks-with-fan-1730716071316522674?extParam=ivf%3Dfalse%26keyword%3Dactive+cooler+resmi+pi+5%26search_id%3D202612220801091543843A4723ED0624V7%26src%3Dsearch&t_id=1797925766151&t_st=12&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Khusus Raspberry Pi 5 |
| 10 | Memori | microSD 32-64 GB High Endurance | Kelas High Endurance / A2 untuk OS & log | Pi 5 | Wajib | 2 | pcs | Rp667.000 | Rp1.334.000 | https://www.tokopedia.com/sandisk-indonesia/sandisk-max-endurance-microsdxc-32gb-100mb-s-for-cctv-ip-cam-1729858769994090466-1736265451659692002?extParam=ivf%3Dtrue%26keyword%3Dmicrosd+max+32+gb+%28fat32%29%26search_id%3D20261222075323FE73F687E5BC5207DC0S%26src%3Dsearch&t_id=1797925766151&t_st=4&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Disarankan High Endurance |
| 11 | Alternatif Kamera | Webcam USB UVC 1080p | Plug-and-play USB (tanpa kabel flex) | Pi 4 & Pi 5 | Opsional | 2 | unit | Rp150.000 | Rp300.000 | https://www.tokopedia.com/gojeteindonesia/webcam-jete-w7-web-cam-full-hd-1080p-kamera-laptop-with-mic-for-live-video-meeting-web-camera-handphone-komputer-auto-focus-1729382317241370265?extParam=ivf%3Dtrue%26keyword%3Dwebcam+usb%26search_id%3D20261222080209CD00692C3BFE5901ARAD%26src%3Dsearch%26whid%3D16178163&t_id=1797925766151&t_st=13&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Alternatif jika ingin menghindari risiko kabel flex CSI |
| 12 | Offline (Nanti) | Modul RTC DS3231 (I2C) | Modul RTC eksternal + baterai koin | Pi 4 | Opsional | 2 | pcs | Rp20.000 | Rp40.000 | https://www.tokopedia.com/kyware/rtc-ds3231-real-time-clock-precision-modul-jam-waktu-i2c-battery-seri-sn-m-1734394484212139030?extParam=ivf%3Dfalse%26keyword%3Dmodul+rtc+ds3231+%28i2c%29%26search_id%3D2026122208022501386BD6D8E0911CATVA%26src%3Dsearch&t_id=1797925766151&t_st=14&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Hanya jika nanti mode offline penuh diterapkan di Pi 4 |
| 13 | Offline (Nanti) | Baterai RTC 2-pin JST | Baterai koin khusus header RTC onboard Pi 5 | Pi 5 | Opsional | 2 | pcs | Rp65.500 | Rp131.000 | https://www.tokopedia.com/nayfastore/paket-adaptor-charger-baterai-tipe-lithium-18650-3-7v-6800mah-soket-jst-ph-2-0-2-pin-1733844497623516707?extParam=ivf%3Dfalse%26keyword%3Dbaterai+rtc+2-pin+jst%26search_id%3D202612220802436DA37DD3139AA414EEYF%26src%3Dsearch&t_id=1797925766151&t_st=15&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result | ? | Hanya jika nanti mode offline penuh diterapkan di Pi 5 |
| 14 | Catatan Pi Zero 2 W | Adaptor micro-USB 5V 2,5A & Kabel mini-CSI 22-to-15 | Hanya relevan bila unit ternyata Pi Zero 2 W | Pi Zero 2 W | Opsional | 2 | set |  | Rp0 |  |  | ML wajib tetap di server kampus bila memakai Pi Zero 2 W |

**Subtotal Wajib Bersama Pi 4 & Pi 5 : Rp451.010**
**Subtotal Wajib Khusus Pi 4 : Rp1.356.310**
**Subtotal Wajib Khusus Pi 5 : Rp1.681.000**
**Total Wajib Opsi Pi 4 : Rp1.807.320**
**Total Wajib Opsi Pi 5 : Rp2.132.010**
**Subtotal Opsional : Rp471.000**

---

## BOM Opsi Alternatif — Seeed Studio XIAO ESP32-S3 Sense

Opsi alternatif apabila Raspberry Pi tidak tersedia/ditarik; pemrosesan ML wajib di server kampus.

| No | Kategori | Nama Komponen | Spesifikasi / Varian Wajib | Wajib/Opsional | Qty (2 Gedung) | Satuan | Harga Satuan (Rp) | Subtotal (Rp) | Link Toko / Marketplace | Tanggal Cek | Status / Catatan |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | MCU & Kamera | Seeed Studio XIAO ESP32-S3 Sense | Include expansion board kamera OV5640/OV3660 fixed-focus, antena U.FL, 2 heatsink, slot SD onboard | Wajib | 2 | unit | Rp254.000 | Rp508.000 | https://www.tokopedia.com/gresstudio/seeed-studio-xiao-esp32s3-2-4g-wifi-ble-mesh-5-0-8mb-1730810225826301815?extParam=ivf%3Dfalse%26keyword%3Dseeed+studio+xiao+esp32-s3+sense%26search_id%3D20261222075254BCA82E41EE7B080BACHR%26src%3Dsearch&t_id=1797925766151&t_st=3&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Digunakan jika Raspberry Pi tidak tersedia/ditarik; ML wajib di server kampus |
| 2 | Memori | microSD max 32 GB (FAT32) | Kelas 10 / High Endurance untuk log offline & debug | Wajib | 2 | pcs | Rp667.000 | Rp1.334.000 | https://www.tokopedia.com/sandisk-indonesia/sandisk-max-endurance-microsdxc-32gb-100mb-s-for-cctv-ip-cam-1729858769994090466-1736265451659692002?extParam=ivf%3Dtrue%26keyword%3Dmicrosd+max+32+gb+%28fat32%29%26search_id%3D20261222075323FE73F687E5BC5207DC0S%26src%3Dsearch&t_id=1797925766151&t_st=4&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Slot onboard mendukung sampai 32 GB FAT32 |
| 3 | Daya | Adaptor USB-C 5V 2A | Adaptor kualitas baik (estimasi puncak sistem ~0,5 A) | Wajib | 2 | unit | Rp23.000 | Rp46.000 | https://www.tokopedia.com/online-cpgga/charger-5v-2a-power-adaptor-tambah-usb-type-c-micro-kabel-untuk-cctv-ip-kamera-phone-charging-1729617299897943843?extParam=ivf%3Dfalse%26keyword%3Dadaptor+usb-c+5v+2a%26search_id%3D202612220753510BB4AEC171052111C4FF%26src%3Dsearch&t_id=1797925766151&t_st=5&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Suplai lewat USB-C board |
| 4 | Opsional I2C | Paket Resistor & Kapasitor (RC Reset) | 1 resistor + 1 kapasitor per unit | Opsional | 2 | set | ? | Rp0 | ? |  | Hanya jika memilih pengkabelan Opsi 1 (I2C) dan modul OLED butuh pulsa reset |
| 5 | Cadangan | Cadangan XIAO ESP32-S3 Sense | Sama seperti baris 1 | Opsional | 1 | unit | Rp254.000 | Rp254.000 | https://www.tokopedia.com/gresstudio/seeed-studio-xiao-esp32s3-2-4g-wifi-ble-mesh-5-0-8mb-1730810225826301815?extParam=ivf%3Dfalse%26keyword%3Dseeed+studio+xiao+esp32-s3+sense%26search_id%3D20261222075254BCA82E41EE7B080BACHR%26src%3Dsearch&t_id=1797925766151&t_st=3&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result |  | Unit cadangan untuk prototipe/perbaikan |
| 6 | Opsional Kamera | Modul Kamera OV5640 Autofocus | Varian autofocus pengganti fixed-focus | Opsional | 2 | pcs | Rp203.500 | Rp407.000 | https://www.tokopedia.com/cncstorebandung/esp32-s3-wroom-n16r8-cam-module-kamera-ov2640-ov5640-ov3660-dev-board-iot-vision-1731127919209776702?extParam=ivf%3Dfalse%26keyword%3Dmodul+kamera+ov5640+autofocus%26search_id%3D202612220755398FE0093BB30D6F1C184K%26src%3Dsearch&t_id=1797925766151&t_st=7&t_pp=search_result&t_efo=search_pure_goods_card&t_ef=goods_search&t_sm=&t_spt=search_result | ? | Hanya jika kamera fixed-focus bawaan kurang tajam pada jarak absen |

**Subtotal Komponen Wajib : Rp1.888.000**
**Subtotal Komponen Opsional : Rp661.000**
**Total Keseluruhan : Rp2.549.000**