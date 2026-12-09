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
