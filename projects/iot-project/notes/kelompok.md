# Pembagian Tugas Kelompok — IoT Absensi

Proyek: Absensi pintar (sidik jari + kamera)  
Anggota: 5 orang  
Konteks teknis: firmware ditulis di **PlatformIO (VSCode)** dalam file **.cpp/.h**, rangkaian direncanakan di **Fritzing** sebelum dirakit nyata.  
Pengadaan komponen adalah tanggung jawab **semua anggota**. Testing dan laporan juga tanggung jawab semua anggota.

## Anggota 1 & 2 — Firmware & Backend/Keamanan (dikerjakan bersama)

Stack: PlatformIO, C++ (.cpp/.h), ESP32-S3, MQTT/HTTP, TLS.

- Struktur proyek PlatformIO: `src/main.cpp`, `lib/`, `include/`, `platformio.ini`.
- Driver: sensor fingerprint (R307/AS608) via UART, modul kamera (OV2640) via I2C/SPI.
- Deep sleep/wake (timer + external interrupt), watchdog.
- Komunikasi: WiFi (WiFiMulti), MQTT (PubSubClient) atau HTTPClient; payload JSON (ArduinoJson).
- Reconnect otomatis, retry dengan backoff, buffer offline di SPIFFS/LittleFS.
- Keamanan: TLS (WiFiClientSecure), sertifikat CA, login broker, token API di NVS (Preferences), tidak hardcode.
- Backend: broker/server lokal/cloud, endpoint REST, penyimpanan template wajah (embedding), autentikasi admin.
- OTA update firmware (opsional) dan versioning.

## Anggota 3 — Hardware & Rangkaian (Fritzing → real)

- Desain skematik di Fritzing: pin mapping ESP32-S3, sensor, kamera, buzzer, LED, LCD/OLED, power.
- Rangkaian nyata di breadboard/PCB, cek koneksi dan noise.
- Casing/enclosure, mounting, akses port USB/tombol.
- Pengukuran arus (multimeter) dan estimasi umur baterai.
- Keselamatan: jika ada relay 220 V, wiring tertutup, terminal block, cek dosen/asisten.

## Anggota 4 — Dashboard & Integrasi (Software)

- Dashboard web (HTML/JS atau framework ringan) dua arah via MQTT/WebSocket/HTTP.
- Tampilan data sensor, status online/offline, kontrol aktuator.
- Visualisasi riwayat/tren kehadiran.
- Integrasi firmware ↔ backend ↔ dashboard; uji end-to-end.
- Uji UX (bisa dipakai orang lain tanpa diajari panjang).

## Anggota 5 — Integrasi Sistem & Dokumentasi Teknis

- Konfigurasi PlatformIO: `platformio.ini` (board, framework, lib_deps, monitor_speed).
- Environment variables/secrets (tidak commit), build & flash, serial monitor.
- Integrasi modul (fingerprint + kamera + komunikasi) dan debugging.
- Dokumentasi teknis: README, pin map, skema Fritzing, cara build/flash.
- Bantu testing dan versioning (Git).

## Pengadaan — Semua Anggota

- Daftar komponen final + harga + link toko.
- Cek anggaran (max Rp400.000/kelompok, termasuk ongkir).
- Pengadaan lewat program studi; revisi jika melebihi anggaran/aturan keselamatan.

## Testing & Laporan — Semua Anggota

- Uji gangguan: cabut WiFi/server, matikan sensor, cek recovery & retry.
- Uji kualitas sistem IoT: otomatis, tepat waktu, efisien, data berguna.
- Pengukuran daya dan estimasi umur baterai.
- Laporan akhir: perubahan dari proposal, hasil uji, pembagian kerja; README & repo rapi.

## Catatan koordinasi

- Semua anggota ikut proposal dan rancangan data/keamanan.
- Git (satu repo), tanpa sandi/token di kode; gunakan `.env`/NVS.
- Sinkronisasi rutin (mis. 2x seminggu) untuk integrasi.
- Pembagian bisa diubah sesuai proyek, tulis final di formulir usulan/proposal.