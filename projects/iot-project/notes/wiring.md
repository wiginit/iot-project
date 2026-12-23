# Wiring & Pin Mapping (ESP32-CAM OV2640 Attendance Device)

## Block diagram (Mermaid)

```mermaid
flowchart LR
    PWR[USB 5V 2A / baterai + boost 5V] --> ESP[ESP32-CAM + OV2640 onboard + shield MB]
    ESP -->|"UART2 GPIO 14/2"| FP[AS608 Fingerprint]
    ESP -->|"I2C GPIO 15/13"| OLED[OLED 0.96 inci]
    ESP -->|"I2C GPIO 15/13"| IO[PCF8574 expander]
    IO --> BTN[Tombol MASUK / KELUAR]
    IO --> LED[LED indikator]
    IO -.->|"opsional"| PIR[PIR]
    ESP <-->|"internal SCCB + DVP"| CAM[Kamera OV2640 onboard]
    ESP -.->|"WiFi"| NET[Server lokal / HTTPS]
```

## Pin mapping (final untuk Fritzing — ESP32-CAM)

| Komponen | Pin ESP32-CAM | Catatan |
| --- | --- | --- |
| Kamera OV2640 (onboard) | Terhubung internal di PCB; tidak ke header | SCCB + parallel DVP internal; tidak ada kabel kamera eksternal |
| Fingerprint R307/AS608 | GPIO 14 (RX ESP32 dari TX AS608), GPIO 2 (TX ESP32 ke RX AS608) | UART2 di-remap; VCC 5 V + GND; logika UART 3.3 V; jangan beri pull-up eksternal pada GPIO 2 |
| Bus I2C (OLED + PCF8574) | GPIO 15 (SDA), GPIO 13 (SCL) | 3.3 V; satu set pull-up 4.7 kΩ ke 3.3 V; OLED 0x3C/0x3D, PCF8574 0x20 |
| OLED 0.96" SSD1306 | VCC 3.3 V, GND, SDA GPIO 15, SCL GPIO 13 | Alamat 0x3C/0x3D; berbagi bus I2C dengan PCF8574 |
| PCF8574 (ekspansi I/O I2C) | VCC 3.3 V, GND, SDA GPIO 15, SCL GPIO 13; A0/A1/A2 ke GND | Alamat 0x20; P0/P1 tombol MASUK/KELUAR; P2 LED; P3 tidak dipakai; P4 PIR (opsional); INT tidak dipakai |
| Tombol MASUK / KELUAR | PCF8574 P0 / P1 ke GND | Active-low; pull-up 10 kΩ ke 3.3 V; debounce software |
| LED + resistor 220Ω | PCF8574 P2 | Active-low: anoda ke 3.3 V lewat 220 Ω, katoda ke P2; dapat dikontrol dari dashboard |
| PIR (opsional) | PCF8574 P4 | VCC 5 V, GND, OUT ke P4; pastikan level keluaran ≤3.3 V |
| Flash LED onboard | GPIO 4 | Bawaan board; dapat dipakai sebagai penerang wajah atau aktuator opsional |
| microSD card slot | Tidak dipakai | Biarkan kosong; pin SD mencakup GPIO 2/4/12/13/14/15; GPIO 2/4/13/14/15 dipakai untuk fungsi lain dan GPIO 12 dibiarkan kosong; jangan aktifkan SD di firmware |
| Power | 5V/GND dari adaptor atau shield; 3.3V internal | Adaptor USB 5V 2A; AS608 VCC 5 V; OLED dan PCF8574 VCC 3.3 V; GND bersama |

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

- **Daya:** adaptor USB 5V 2A masuk ke port USB shield ESP32-CAM-MB (umumnya Micro-USB; cek unit) atau ke pin 5V/GND. Sambungkan GND adaptor ke GND board dan semua modul.
- **Rel 3.3 V:** pin 3V3 board memberi daya ke OLED dan PCF8574. Jangan memberi AS608 dari pin 3V3; AS608 memakai VCC 5 V.
- **Dekopling:** pasang 100 nF + 10–100 µF di dekat input 5 V; pasang 100 nF di dekat VCC AS608 dan OLED.
- **Pull-up I2C:** satu set resistor 4.7 kΩ dari SDA dan SCL ke 3.3 V. Cek apakah modul OLED/PCF8574 sudah punya pull-up; jangan pasang ganda jika sudah ada.
- **Alamat I2C:** OLED 0x3C/0x3D; PCF8574 0x20 dengan A0, A1, A2 ke GND. Jika alamat bentrok, ubah pin alamat PCF8574.
- **Tombol:** P0 ke tombol MASUK ke GND; P1 ke tombol KELUAR ke GND. Pasang pull-up 10 kΩ dari P0 dan P1 ke 3.3 V.
- **LED:** 3.3 V -> resistor 220 Ω -> anoda LED; katoda LED -> P2. P2 rendah = LED menyala.
- **AS608:** VCC 5 V; GND; TX AS608 -> GPIO 14; RX AS608 -> GPIO 2. Logika UART 3.3 V. Jangan pasang pull-up ke GPIO 2. Uji upload firmware dengan AS608 terpasang.
- **PIR (opsional):** VCC 5 V; GND; OUT -> P4. Atur modul agar keluaran tidak lebih dari 3.3 V.
- **Flash LED:** GPIO 4 sudah tersambung onboard. Tidak perlu kabel tambahan. Jangan aktifkan microSD.
- **Kamera:** onboard; tidak ada kabel DVP/SCCB eksternal.

## Catatan

- Mapping pin di atas adalah mapping final untuk Fritzing. Verifikasi ulang dengan datasheet board ESP32-CAM (pinout kompatibel AI-Thinker) sebelum wiring.
- GPIO 0 (XCLK kamera dan boot), GPIO 16 (PSRAM CS), GPIO 1/3 (UART0 USB shield), GPIO 33 (LED merah onboard), dan seluruh pin kamera internal tidak boleh dipakai untuk periferal lain. GPIO 12 dibiarkan kosong karena strapping flash.
- Shield ESP32-CAM-MB (CH340) dipakai untuk upload firmware dan pengujian.
- ESP32-CAM, kamera OV2640, dan WiFi dapat menarik lebih dari 300 mA saat puncak. Gunakan adaptor 5V 2A dan kabel pendek yang baik.
- LDR dan buzzer tidak dipakai pada tahap ini. P3 PCF8574 dibiarkan kosong.
- Jangan pasang microSD card pada tahap ini. Slot dibiarkan kosong; offline queue memakai LittleFS di flash internal 4 MB.
- Hemat daya: kamera onboard hanya diaktifkan saat absen. Tidak ada power gate kamera terpisah pada board ini.
- Jangan hubungkan relay 220 V tanpa inspeksi dosen/asisten.
- Anggaran: paket board + kamera Rp31.700; total komponen wajib Rp331.700; total dengan ongkos kirim Rp20.000 menjadi Rp351.700 (di bawah batas Rp400.000 dengan sisa Rp48.300). Rincian ada di `drafts/rab_v2.md`.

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
