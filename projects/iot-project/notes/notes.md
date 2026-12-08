# Notes — IoT-project

Working notes, sources, and fragments.

## Ide proyek: Absensi pintar (fingerprint + kamera)

Sistem absensi untuk kelas/ruang lab yang mencatat kehadiran memakai sidik jari dan verifikasi wajah lewat kamera. Tujuan: mengurangi titip absen dan memastikan yang hadir benar-benar orangnya.

### Alur kerja

1. Pengguna tempel jari ke sensor fingerprint.
2. ESP32-S3 verifikasi sidik jari (ID pengguna).
3. Kamera (ESP32-CAM atau modul kamera) ambil foto wajah.
4. Sistem cocokkan wajah dengan data terdaftar (lokal atau server).
5. Jika cocok, kirim data absensi ke server/broker (JSON via MQTT/HTTP).
6. Dashboard tampilkan status hadir, waktu, dan foto bukti.
7. Jika tidak cocok, kirim status gagal dan bunyikan buzzer.

### Komponen yang dibutuhkan

- ESP32-S3 DevKit (dari lab)
- Sensor fingerprint (R307/AS608) — komponen baru
- Modul kamera (ESP32-CAM atau OV2640) — komponen baru
- LCD/OLED untuk status (opsional)
- Buzzer + LED indikator
- Relay (jika pintu otomatis, opsional)

### Data yang dikirim (JSON)

```json
{
  "device_id": "absensi-01",
  "user_id": "12345",
  "fingerprint_match": true,
  "face_match": true,
  "timestamp": "2026-12-09T08:00:00",
  "photo_url": "https://server/foto/12345.jpg",
  "status": "hadir"
}
```

### Topik / endpoint

- MQTT: `absensi/data` (publish), `absensi/cmd` (subscribe perintah admin)
- HTTP: `POST /api/attendance`, `GET /api/users`

### Keamanan

- Broker MQTT wajib TLS + login.
- Foto wajah disimpan di server, bukan di perangkat.
- Token API disimpan di NVS/secret, bukan di kode.
- Hanya admin yang boleh mendaftar sidik jari/wajah baru.

### Hemat daya

- Kamera dan sensor fingerprint hanya aktif saat ada trigger (tombol/PIR).
- Deep sleep antar absensi; wake up via interrupt.
- Interval kirim data bisa diatur.

### Ketahanan

- Reconnect WiFi/server otomatis.
- Kalau sensor gagal dibaca, kirim status error dan tidak berhenti.
- Simpan absensi sementara di SPIFFS jika offline, kirim ulang saat online.

### Catatan anggaran

- Sensor fingerprint ~Rp150.000
- Modul kamera ~Rp120.000
- Total masih di bawah Rp400.000 (belum ongkir)

### Open questions

- Cocokkan wajah di perangkat (edge) atau di server?
- Butuh liveness detection (anti foto) atau cukup verifikasi?
- Berapa kapasitas sidik jari yang didukung modul?
- Apakah perlu mode offline penuh (tanpa server)?