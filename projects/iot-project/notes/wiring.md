# Wiring & Pin Mapping (ESP32-S3 Attendance Device)

## Block diagram (Mermaid)

```mermaid
flowchart LR
    PWR[USB 5V / TP4056 + Li-ion] --> ESP[ESP32-S3 DevKit]
    ESP -- UART --> FP[Fingerprint R307/AS608]
    ESP -- I2C/SPI --> CAM[Camera OV2640]
    ESP --> BUZ[Buzzer]
    ESP --> LED[LED + resistor]
    ESP --> LCD[LCD/OLED opsional]
    PIR[PIR opsional] --> ESP
    BTN[Push button opsional] --> ESP
    ESP -. WiFi .-> NET[MQTT/HTTPS Server]
```

## Pin mapping (draft, finalise in Fritzing)

| Komponen | Pin ESP32-S3 | Catatan |
| --- | --- | --- |
| Fingerprint R307 (TX/RX) | GPIO 17 / 18 (UART2) | Power 3.3/5 V + GND |
| Camera OV2640 | I2C SDA GPIO 8, SCL GPIO 9; data pins D0-D7 sesuai modul | Power 3.3 V + GND |
| Buzzer | GPIO 5 | Output digital |
| LED + resistor 220Ω | GPIO 6 | Output digital |
| PIR (opsional) | GPIO 7 | Input, wake source |
| Push button (opsional) | GPIO 14 | Input pull-up |
| LCD/OLED (opsional) | I2C SDA GPIO 8, SCL GPIO 9 | Alamat I2C |
| Power | 5V (USB) / 3.3V rail | TP4056 untuk baterai |

## Catatan

- Pin di atas adalah draf; verifikasi dengan Fritzing dan datasheet modul.
- Jangan hubungkan relay 220 V tanpa inspeksi dosen/asisten.
- Power-gate kamera/sensor/backlight untuk hemat daya.

## Alternatif: Raspberry Pi / XIAO ESP32-S3 Sense (Proposal v2)

Catatan: pin mapping di bawah berlaku untuk `drafts/proposal_v2.md` (opsi Raspberry Pi 4/5 atau Seeed Studio XIAO ESP32-S3 Sense). Pin ESP32-S3 di atas tetap berlaku untuk proposal pertama.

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
