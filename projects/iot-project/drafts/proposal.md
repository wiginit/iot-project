# Proposal — Sistem Absensi IoT (Sidik Jari + Kamera)

## 1. Masalah yang ingin diselesaikan

Absensi kehadiran dosen dan petugas kampus sering dilakukan manual (tanda tangan/ input pada sistem akademik), sehingga rawan lupa, terlambat, titip absen, dan rekap salah. Sistem ini bertujuan memudahkan absensi cepat (1–2 detik) di lokasi strategis, mencegah titip absen lewat verifikasi biometrik, dan menyediakan data kehadiran real-time dengan audit.

Pengguna utama: dosen dan tenaga kependidikan. Manajemen/admin memantau dan merekap kehadiran.

## 2. Kebutuhan sistem

- Data yang dipantau: identitas pengguna (sidik jari + wajah), waktu check-in/check-out, status hadir/tidak, status perangkat online/offline.
- Yang dikendalikan: aktuator indikator (LED/buzzer), pintu (opsional via relay).
- Frekuensi data: setiap absensi (event-based), plus heartbeat status perangkat (mis. tiap 60 detik).
- Mode hemat daya: deep sleep antar absensi, wake via interrupt/tombol/PIR.

## 2b. Pemenuhan syarat minimum (Tabel 1)

| Syarat (Tabel 1) | Pemenuhan dalam proyek |
| --- | --- |
| Papan | ESP32-S3 DevKit (dari lab) |
| Sensor (≥2 besaran berbeda) | Sidik jari (biometrik), kamera (wajah) |
| Aktuator (≥1, jarak jauh) | Buzzer + LED indikator; (opsional) relay untuk pintu |
| Otomasi | Notifikasi/buzzer saat gagal; auto check-in pass-by (face); perangkat mengirim status "hidup/online" tiap 60 detik (mis. lewat MQTT/HTTP) agar dashboard tahu perangkat masih aktif |
| Komunikasi | WiFi + MQTT (TLS) atau HTTP (HTTPS); payload JSON |
| Keamanan | TLS+login (MQTT) / HTTPS+token (HTTP); sandi/token di NVS; tanpa broker publik tanpa akun; tanpa `setInsecure()`/`curl -k`; tanpa hardcode secrets; tanpa cloud berbayar |
| Server & dashboard | Broker/server lokal atau cloud gratis; dashboard dua arah (data + perintah, status online/offline) |
| Hemat daya | Deep sleep antar absensi, wake via interrupt/timer; pengukuran arus & umur baterai |
| Ketahanan | Reconnect otomatis; jika sensor gagal, kirim status error dan tidak berhenti; buffer offline di SPIFFS |
| Status perangkat | Dashboard menunjukkan online/offline |
| Casing | Enclosure (kotak plastik/akrilik/3D print), rangkaian kokoh |

## 3. Arsitektur sistem (detail)

**Lapisan:**
- **Edge (ESP32-S3):** akuisisi biometrik (sidik jari + frame wajah), kontrol aktuator, manajemen daya, buffer offline.
- **Fog (gateway lokal, opsional):** pencocokan wajah + liveness, cache data pengguna, kontrol lokal saat internet putus.
- **Cloud/server:** penyimpanan, audit, manajemen pengguna, dashboard.

**Alur data (event check-in):**
1. Trigger (tombol/PIR/timer RTC) membangunkan perangkat dari deep sleep.
2. Baca sidik jari:
   - Jika cocok → ambil frame wajah sebagai audit.
   - Jika tidak cocok/tidak terbaca/tidak terdaftar (mis. lupa sidik jari) → masuk jalur fallback pass-by face recognition.
3. Fallback pass-by (hanya jika kepercayaan tinggi): multi-frame voting + liveness gate; jika skor 0.60–0.85 (ragu) → tahan dan minta verifikasi manual (fingerprint ulang atau approval admin); jika ≤0.60 → tolak.
4. Susun payload JSON (termasuk skor, status, dan referensi foto) dan kirim via MQTT (TLS) atau HTTPS.
5. Verifikasi server/fog (sidik jari + ambang wajah) → keputusan hadir/ditolak; batas waktu/lokasi diterapkan.
6. Simpan data + audit trail (frame + skor + operator) dan tampilkan status (LED/buzzer/LCD).
7. Kembali ke deep sleep setelah grace period; jika baterai rendah, paksa sleep + alert.

```plantuml
@startuml
skinparam activityBackgroundColor #f6f4f1
skinparam activityBorderColor #171412
title User Flow Absensi

start
:Trigger (tombol/PIR/timer RTC);
:Bangun dari deep sleep;
:Baca sidik jari;
if (Sidik jari cocok?) then (ya)
  :Ambil frame wajah (audit);
else (tidak / lupa / tidak terdaftar)
  :Pass-by face recognition;
  if (Skor >= 0.85?) then (tinggi)
    :Auto check-in;
  elseif (Skor 0.60-0.85?) then (ragu)
    :Tahan + verifikasi manual;
  else (rendah)
    :Tolak;
    stop
  endif
endif
:Susun payload JSON;
:Kirim via MQTT TLS / HTTPS;
:Verifikasi server/fog;
:Simpan data + audit trail;
:Tampilkan status LED/buzzer/LCD;
if (Baterai rendah?) then (ya)
  :Paksa sleep + alert;
else (tidak)
  :Grace period;
endif
:Deep sleep;
stop
@enduml
```

**Komunikasi & ketahanan:**
- MQTT (TLS): publish `absensi/data`, subscribe `absensi/cmd`; atau HTTPS `POST /api/attendance`.
- Heartbeat status tiap 60 detik untuk status online/offline.
- Reconnect otomatis; buffer di SPIFFS saat offline.

**Keamanan & data:**
- TLS/HTTPS, token/sandi di NVS, foto hanya di server, template/embedding di perangkat.
- Pass-by face recognition (fallback) dengan ambang kepercayaan, multi-frame voting, liveness gate, fallback manual, dan audit trail.

**Diagram (Mermaid):**

```mermaid
flowchart TB
  subgraph Edge[Edge - ESP32-S3]
    SENS[PIR / Tombol / Timer]
    FP[Sensor Sidik Jari]
    CAM[Kamera OV2640]
    ACT[Buzzer / LED / LCD]
    ESP[ESP32-S3]
  end
  subgraph Fog[Fog - Gateway opsional]
    GW[Pencocokan Wajah + Liveness + Cache]
    DEC{Skor wajah?}
  end
  subgraph Cloud[Cloud / Server]
    SRV[Penyimpanan + Audit + Dashboard]
    MAN[Approval Manual / Admin]
  end
  SENS --> ESP
  FP -->|cocok| ESP
  FP -->|gagal| CAM
  CAM --> GW
  GW --> DEC
  DEC -->|tinggi >=0.85| SRV
  DEC -->|ragu 0.60-0.85| MAN
  DEC -->|rendah <=0.60| ACT
  ESP --> ACT
  ESP -. MQTT TLS / HTTPS .-> GW
  GW -. sinkronisasi .-> SRV
  ESP -. HTTPS langsung .-> SRV
  MAN -. keputusan .-> SRV
```

**Diagram (PlantUML):**

```plantuml
@startuml
skinparam componentStyle rectangle
title Arsitektur Sistem Absensi IoT

package "Edge (ESP32-S3)" {
  [PIR / Tombol / Timer] as SENS
  [Sensor Sidik Jari] as FP
  [Kamera OV2640] as CAM
  [Buzzer / LED / LCD] as ACT
  [ESP32-S3] as ESP
}

package "Fog (Gateway opsional)" {
  [Pencocokan Wajah + Liveness + Cache] as GW
  [Decision: Skor Wajah] as DEC
}

package "Cloud / Server" {
  [Penyimpanan + Audit + Dashboard] as SRV
  [Approval Manual / Admin] as MAN
}

SENS --> ESP
FP --> ESP : cocok
FP --> CAM : gagal / lupa
CAM --> GW
GW --> DEC
DEC --> SRV : tinggi >= 0.85
DEC --> MAN : ragu 0.60-0.85
DEC --> ACT : rendah <= 0.60
ESP --> ACT
ESP ..> GW : MQTT TLS / HTTPS
GW ..> SRV : sinkronisasi
ESP ..> SRV : HTTPS langsung
MAN ..> SRV : keputusan
@enduml
```

![Taskflow](../../../exports/taskflow.png)

## 4. Skema rangkaian (detail pin)

Base board: ESP32-S3 DevKit (dari lab), catu 5 V via USB-C atau power bank/baterai (TP4056 + proteksi).

| Komponen | Pin ESP32-S3 | Interface / Catatan |
| --- | --- | --- |
| Fingerprint R307/AS608 | GPIO 17 (TX), GPIO 18 (RX) | UART2; power 3.3/5 V + GND |
| Kamera OV2640 | I2C SDA GPIO 8, SCL GPIO 9; data pins D0–D7 sesuai modul | SCCB untuk konfigurasi; power 3.3 V + GND |
| Buzzer | GPIO 5 | Output digital |
| LED + resistor 220Ω | GPIO 6 | Output digital |
| PIR (opsional) | GPIO 7 | Input, wake source |
| Push button (opsional) | GPIO 14 | Input pull-up |
| LCD/OLED (opsional) | I2C SDA GPIO 8, SCL GPIO 9 | Alamat I2C sesuai modul |
| Power | 5 V (USB) / 3.3 V rail | TP4056 untuk baterai; kapasitor dekupling dekat sensor |

Catatan: pin di atas adalah draf awal; finalisasi di Fritzing setelah cek datasheet modul. Jangan hubungkan relay 220 V tanpa inspeksi.

## 5. Rancangan data

Payload JSON (contoh):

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

Topik/endpoint:

- MQTT: `absensi/data` (publish), `absensi/cmd` (subscribe).
- HTTP: `POST /api/attendance`, `GET /api/users`.

## 6. Rancangan keamanan

- Broker MQTT wajib TLS + login; HTTP wajib HTTPS + token.
- Sandi/token disimpan di NVS, tidak hardcode di kode.
- Foto wajah disimpan di server; perangkat hanya menyimpan template/embedding.
- Hanya admin yang boleh mendaftar sidik jari/wajah baru.
- Liveness: MVP tanpa liveness; challenge-response (kedip) sebelum demo final; ML server sebagai nilai plus.
- Pass-by face recognition (fallback untuk "lupa absen"): auto-log hanya jika kepercayaan tinggi (threshold), multi-frame voting, liveness gate, fallback ke fingerprint/manual, human-in-the-loop untuk kasus ragu, batas waktu/lokasi, dan audit trail (frame + skor).

## 7. Daftar komponen final (estimasi)

| Komponen | Sumber | Harga (Rp) |
| --- | --- | --- |
| ESP32-S3 DevKit + kabel USB-C | Lab | 0 |
| Breadboard, jumper, resistor | Lab | 0 |
| Push button (opsional, dari lab) | Lab | 0 |
| LED | Lab | 0 |
| Sensor fingerprint R307/AS608 | Baru | ~150.000 |
| Modul kamera OV2640/ESP32-CAM | Baru | ~120.000 |
| Buzzer, LCD/OLED (opsional) | Baru | ~50.000 |
| PIR sensor (opsional) | Baru | ~20.000 |
| Modul charger TP4056 + baterai Li-ion (opsional) | Baru | ~30.000 |
| Casing, terminal block, baut | Baru | ~50.000 |
| **Total (komponen baru, tanpa opsi baterai)** |  | **~370.000** (di bawah Rp400.000) |

Harga memakai harga saat daftar dibuat; sertakan link toko pada daftar final.

## 8. Pembagian peran (6 orang)

| Kelompok | Anggota | Tanggung jawab |
| --- | --- | --- |
| Hardware | 1 & 2 | Desain (Fritzing) + build (rakit, casing, pengukuran, keselamatan) |
| Firmware & Backend/Keamanan | 3 & 4 | PlatformIO/.cpp, komunikasi, server, TLS, API |
| Dashboard & UX | 5 & 6 | Dashboard dua arah, visualisasi, uji UX |

Pengadaan, integrasi, dokumentasi teknis, testing, dan laporan adalah tanggung jawab semua anggota.

## 9. Rencana kerja

1. Proposal & rancangan data/keamanan (semua).
2. Desain rangkaian di Fritzing + daftar komponen (Anggota 1 & 2).
3. Firmware dasar + komunikasi (Anggota 3 & 4).
4. Backend + endpoint + dashboard (Anggota 3–6).
5. Integrasi end-to-end + uji gangguan (semua).
6. Uji kualitas (otomatis, tepat waktu, efisien, data berguna) + pengukuran daya (semua).
7. Laporan akhir + README + repository rapi (semua).

## 10. Manajemen daya

- State: deep sleep (default), light sleep/idle, active (check-in).
- Wake: tombol/PIR/timer RTC; active window singkat (baca sensor → frame → verifikasi → kirim → status).
- Sleep: setelah check-in + grace period, atau tidak ada gerakan N menit, atau baterai rendah.
- Kontrol periferal: power-gate kamera/sensor/backlight; matikan WiFi/BT saat idle; turunkan clock CPU.
- Baterai: pantau tegangan, peringatan threshold, shutdown aman; charger dengan proteksi.
- Perkiraan beban aktif: ~400–500 mA puncak (ESP32-S3 WiFi + fingerprint + kamera + buzzer/LCD); USB 5 V/power bank cukup; untuk baterai Li-ion gunakan TP4056 + regulator stabil (perhatikan dropout) dan kapasitor dekupling.
- Catatan: pass-by face (kamera selalu on) bertentangan dengan deep sleep → gunakan wake via PIR + jendela aktif singkat.

## 11. Hysteresis & PIR (opsional)

Penggunaan hysteresis dalam proyek:
- Wake/sleep (hanya jika memakai PIR/kamera motion): bangun jika gerakan ≥3 detik; tidur jika tidak ada gerakan ≥60 detik (mencegah wake-sleep berulang). Tanpa PIR, pakai tombol/timer RTC.
- Alert baterai: nyala di 20%, mati di 25% (mencegah alert flapping).
- Threshold biometrik (pass-by face): auto-accept ≥0.85; auto-reject ≤0.60; 0.60–0.85 = ragu → manual (mencegah accept/reject bolak-balik).
- Aktuator (jika ada): nyala/mati dengan deadband (mencegah switching berulang).

- PIR adalah hardware opsional untuk wake berbasis gerakan; bukan wajib (bisa pakai tombol/timer RTC/deteksi gerak kamera).
- Jika memakai PIR: tambahkan ke daftar komponen dan power-gate untuk hemat daya.

## 12. Referensi terkait

Lihat `notes/notes.md` (bagian referensi) dan `notes/masalah.md`.