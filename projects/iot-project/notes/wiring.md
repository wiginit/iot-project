# Wiring & Pin Mapping (ESP32-S3 DevKit + ESP32-CAM OV2640)

## Block diagram (Mermaid)

```mermaid
flowchart LR
    PWR[USB 5V 2A / baterai + boost 5V] --> S3[ESP32-S3 DevKit Lab]
    PWR --> CAMB[ESP32-CAM + OV2640 onboard]
    S3 -->|"UART2 GPIO 17/18"| FP[AS608 Fingerprint]
    S3 -->|"I2C GPIO 8/9"| OLED[OLED 0.96 inci]
    S3 -->|"GPIO 14/15"| BTN[Tombol MASUK / KELUAR]
    S3 -->|"GPIO 6"| LED[LED indikator]
    S3 <-->|"UART1 GPIO 10/11 (4 kabel)"| CAMB
    CAMB <-->|"internal SCCB + DVP"| CAM[Kamera OV2640 onboard]
    S3 -.->|"WiFi"| NET[Server lokal / HTTPS]
```

## Pin mapping (final untuk Fritzing — ESP32-S3 DevKit + ESP32-CAM)

Board utama adalah **ESP32-S3 DevKit** (dari lab). **ESP32-CAM OV2640** dipakai khusus sebagai modul kamera UART yang terhubung lewat **4 kabel** (`5V`, `GND`, `TX`, `RX`). Tidak memakai PCF8574.

| Komponen | Pin ESP32-S3 DevKit | Catatan |
| --- | --- | --- |
| ESP32-CAM (modul kamera UART) | GPIO 10 (TX S3 → RX CAM), GPIO 11 (RX S3 ← TX CAM) | Hubungkan ke GPIO 14 (RX) dan GPIO 13 (TX) di ESP32-CAM agar kabel tidak perlu dilepas saat upload USB; logika 3,3 V; VCC 5 V + GND bersama |
| Fingerprint R307/AS608 | GPIO 17 (TX S3 → RX AS608), GPIO 18 (RX S3 ← TX AS608) | UART2; VCC 5 V + GND; ukur tegangan TX AS608 dengan multimeter untuk memastikan logika 3,3 V sebelum dipasang ke GPIO 18 |
| OLED 0.96" SSD1306 | GPIO 8 (SDA), GPIO 9 (SCL) | I2C; alamat 0x3C/0x3D; VCC 3,3 V + GND |
| Tombol MASUK | GPIO 14 | Input pull-up (internal/eksternal), active-low ke GND; debounce software; mendukung wake dari deep sleep |
| Tombol KELUAR | GPIO 15 | Input pull-up (internal/eksternal), active-low ke GND; debounce software; mendukung wake dari deep sleep |
| LED + resistor 220Ω | GPIO 6 | Output digital; anoda ke GPIO 6 lewat 220 Ω, katoda ke GND (atau active-low); dapat dikontrol dari dashboard |
| Flash LED onboard (ESP32-CAM) | GPIO 4 (di ESP32-CAM) | Bawaan board ESP32-CAM; dikontrol lokal oleh firmware kamera bila butuh penerang tambahan |
| microSD card slot (ESP32-CAM) | Tidak dipakai | Biarkan kosong; pin SD mencakup GPIO 2/4/12/13/14/15; GPIO 13/14 dipakai UART ke S3 dan GPIO 12 dibiarkan kosong |
| Power | 5V / 3V3 / GND | Adaptor USB 5V 2A mencatu ESP32-S3, ESP32-CAM, dan AS608; OLED VCC 3,3 V; GND semua modul terhubung bersama |

## Koneksi internal kamera OV2640 (onboard)

Kamera OV2640 sudah tersambung ke ESP32-CAM di PCB. Tidak ada kabel DVP atau SCCB eksternal. Pin internal berikut tidak tersedia di header untuk periferal lain.

| Grup | Sinyal | GPIO internal ESP32-CAM |
| --- | --- | --- |
| SCCB | SIOD (SDA), SIOC (SCL) | 26, 27 |
| DVP | XCLK, PCLK, VSYNC, HREF | 0, 22, 25, 23 |
| DVP | D0–D7 | 5, 18, 19, 21, 36, 39, 34, 35 |
| Kontrol | PWDN, RESET | 32, tidak terhubung (-1) |

Di Fritzing, gambar ESP32-CAM dan kamera OV2640 sebagai satu blok onboard; tidak perlu menggambar jalur DVP/SCCB kamera.

## Checklist wiring final (untuk Fritzing)

- **Daya:** adaptor USB 5V 2A mencatu rel 5 V untuk ESP32-S3, ESP32-CAM, dan AS608. Sambungkan GND adaptor ke GND kedua board dan semua modul.
- **Rel 3.3 V:** pin 3V3 ESP32-S3 memberi daya ke OLED. Jangan memberi daya AS608 dari pin 3V3; AS608 memakai VCC 5 V.
- **Dekopling:** pasang 100 nF + 10–100 µF di dekat input 5 V; pasang 100 nF di dekat VCC AS608 dan OLED.
- **Kabel S3 ↔ ESP32-CAM (4 kabel):** `5V` ↔ `5V`, `GND` ↔ `GND`, `GPIO 10` (TX S3) → `GPIO 14` (RX CAM), `GPIO 11` (RX S3) ← `GPIO 13` (TX CAM).
- **OLED (I2C):** `GPIO 8` (SDA), `GPIO 9` (SCL), VCC 3,3 V, GND. Alamat `0x3C`/`0x3D`.
- **Tombol:** `GPIO 14` ke tombol MASUK ke GND; `GPIO 15` ke tombol KELUAR ke GND (pull-up internal/eksternal ke 3,3 V).
- **LED:** `GPIO 6` -> resistor 220 Ω -> anoda LED; katoda LED -> GND.
- **AS608:** VCC 5 V; GND; TX AS608 -> `GPIO 18`; RX AS608 <- `GPIO 17`. Ukur tegangan TX AS608 (harus 3,3 V) sebelum dipasang ke `GPIO 18`.
- **Kamera:** onboard di ESP32-CAM; tidak ada kabel DVP/SCCB eksternal. Slot microSD dibiarkan kosong.

## Catatan

- Mapping pin di atas adalah mapping final untuk Fritzing. Verifikasi ulang pinout varian ESP32-S3 DevKit fisik (pastikan `GPIO 8, 9, 10, 11, 14, 15, 17, 18` tidak bentrok dengan PSRAM/RGB LED bawaan) dan datasheet ESP32-CAM sebelum wiring.
- Pada ESP32-CAM: GPIO 0, GPIO 16 (PSRAM CS), GPIO 1/3 (UART0 USB shield), GPIO 33, dan seluruh pin kamera internal tidak dipakai untuk periferal lain. GPIO 12 dibiarkan kosong karena strapping flash.
- Shield ESP32-CAM-MB (CH340) dipakai untuk upload firmware kamera.
- ESP32-S3 (WiFi), ESP32-CAM (kamera OV2640), dan AS608 dapat menarik lonjakan arus besar saat aktif bersamaan. Gunakan adaptor 5V 2A yang baik dan kabel pendek.
- PCF8574, LDR, dan buzzer tidak dipakai pada tahap ini.
- Jangan pasang microSD card pada tahap ini. Offline queue memakai LittleFS di flash internal ESP32-S3.
- Jangan hubungkan relay 220 V tanpa inspeksi dosen/asisten.
- Anggaran: ESP32-S3 dan casan USB Type-C 5V 2A dari lab Rp0; paket ESP32-CAM + kamera Rp31.700; total komponen wajib Rp296.700; total dengan ongkos kirim Rp20.000 menjadi Rp316.700 (di bawah batas Rp400.000 dengan sisa Rp83.300). Rincian ada di `drafts/rab_v2.md`.

## Plan B: Pin Mapping Raspberry Pi 4 / Pi 5 (Komponen v2 yang Sama)

Jika memakai Plan B (Raspberry Pi 4/5 aset kampus menggantikan ESP32-S3 sebagai pengendali utama sekaligus server lokal), komponen yang dipakai tetap sama:

| Komponen | Pin Fisik Raspberry Pi | BCM GPIO / Port | Catatan |
| --- | --- | --- | --- |
| ESP32-CAM + Shield MB | Port USB Pi | `/dev/ttyUSB0` | Kabel Micro-USB langsung ke USB Pi (daya + JPEG transfer) |
| AS608 Fingerprint | Pin 2 (`5V`), Pin 6 (`GND`), Pin 8 (`TXD`), Pin 10 (`RXD`) | `GPIO 14` (TX), `GPIO 15` (RX) | Matikan serial console di `raspi-config`; cek tegangan TX AS608 = 3,3 V |
| OLED 0.96" SSD1306 | Pin 1 (`3,3V`), Pin 9 (`GND`), Pin 3 (`SDA`), Pin 5 (`SCL`) | `GPIO 2` (SDA), `GPIO 3` (SCL) | Bus I2C standar Pi |
| Tombol MASUK / KELUAR | Pin 11 / Pin 13 + `GND` | `GPIO 17` / `GPIO 27` | Pull-up software |
| LED + resistor 220 Ω | Pin 15 + `GND` | `GPIO 22` | Output digital |

## Arsip alternatif yang tidak dipilih (Raspberry Pi / XIAO ESP32-S3 Sense)

Catatan: bagian ini disimpan sebagai arsip. Rancangan aktif `drafts/proposal_v2.md` memakai ESP32-CAM OV2640 + shield MB, bukan Raspberry Pi atau XIAO. Pin mapping di bawah tidak dipakai.

### Raspberry Pi 4 / Pi 5 (OLED mode SPI default)

| Komponen | Pin Fisik (40-pin) | BCM GPIO | Catatan |
| --- | --- | --- | --- |
| R503 Fingerprint (VCC/3.3VT/GND) | Pin 1 (3.3V) & GND | - | Logika 3,3V cocok langsung |
| R503 RXD (dari Pi TX) | Pin 8 | GPIO 14 (TXD) | Matikan serial console OS |
| R503 TXD (ke Pi RX) | Pin 10 | GPIO 15 (RXD) | Port UART (/dev/serial0) |
| OLED 2.42" SCL/CLK | Pin 23 | GPIO 11 (SCLK) | Bus SPI0 terpisah dari slot microSD |
| OLED SDA/MOSI | Pin 19 | GPIO 10 (MOSI) | Data SPI ke OLED |
| OLED CS | Pin 24 | GPIO 8 (CE0) | Chip select |
| OLED DC | Pin 22 | GPIO 25 | Data/Command |
| OLED RES | Pin 18 | GPIO 24 | Reset |
| Tombol MASUK | Pin 11 | GPIO 17 | Internal pull-up + debounce software |
| Tombol KELUAR | Pin 13 | GPIO 27 | Internal pull-up + debounce software |
| Buzzer (via NPN) | Pin 15 | GPIO 22 | Resistor basis ~1 kΩ |
| Cadangan I2C / RTC | Pin 3 / Pin 5 | GPIO 2 / GPIO 3 | Siap untuk DS3231 (Pi 4) |

### Seeed Studio XIAO ESP32-S3 Sense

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

Catatan XIAO: pin CS microSD berada pada GPIO21 internal. Opsi 1 (I2C) butuh solder resistor SMD pada modul OLED; Opsi 2 (SPI) memakai semua 11 pin. Pesan debug boot selalu muncul pada D6/TX, sehingga buzzer sengaja tidak ditempatkan di pin tersebut.
