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

### Liveness detection (anti-spoofing) kamera

Pertanyaan: apakah perlu liveness detection? Kalau hanya verifikasi wajah statis, rawan spoofing (foto/video di HP). Tapi menambah ML di ESP32-S3 berat.

Opsi:

- **Tanpa liveness (baseline)**: cocokkan wajah dengan template.
  - Jika dipakai: implementasi paling cepat, beban CPU/ramah baterai, cocok untuk MVP/demo.
  - Pertimbangan: rentan spoofing (foto/video), false accept lebih tinggi, tidak cocok untuk penilaian keamanan tinggi, perlu pengawasan manual saat demo.

- **Liveness sederhana (challenge-response)**: minta pengguna kedip/gerak kepala; sistem cek perubahan antar frame.
  - Jika dipakai: tanpa model ML berat, cukup analisis frame (perbedaan piksel/landmark), tetap ringan di ESP32-S3.
  - Pertimbangan: masih bisa ditipu video yang punya kedip, butuh instruksi jelas ke pengguna, waktu absensi lebih lama, rentan pencahayaan buruk, perlu threshold gerakan yang tepat.

- **Liveness berbasis ML di server**: kirim beberapa frame, server jalankan model (blink/head pose/depth).
  - Jika dipakai: akurasi lebih tinggi, model bisa lebih besar, data terpusat untuk audit.
  - Pertimbangan: butuh koneksi stabil, latensi lebih tinggi, beban server, privasi foto di jaringan, biaya hosting, perlu fallback offline.

- **Liveness di perangkat (edge ML)**: model kecil (TinyML) di ESP32-S3.
  - Jika dipakai: hemat bandwidth, bisa offline, respons cepat, privasi lebih baik.
  - Pertimbangan: akurasi terbatas, memori/CPU ketat, model harus dioptimasi (quantization), update model sulit, perlu dataset lokal.

Tabel pertimbangan cepat:

| Opsi | Kelebihan utama | Risiko utama | Cocok untuk |
| --- | --- | --- | --- |
| Tanpa liveness | Cepat, ringan | Spoofing, false accept | MVP/demo awal |
| Challenge-response | Tanpa ML berat | Ditipu video, UX lebih lama | Demo final |
| ML di server | Akurat, audit | Latensi, koneksi, privasi | Versi lanjut |
| Edge ML | Offline, privasi | Akurasi, memori | Nilai plus |

Rekomendasi awal: mulai tanpa liveness untuk MVP, lalu tambah challenge-response (kedip) sebelum demo final. Liveness ML di server sebagai nilai plus jika waktu cukup.

Hal yang perlu dicatat:
- Simpan hanya embedding/template wajah, bukan foto mentah, untuk privasi.
- Ambang batas (threshold) perlu diuji dengan beberapa orang dan kondisi cahaya.
- Catat false accept/reject saat uji.

### Arsitektur pemrosesan: edge vs fog vs cloud

Pilihan di mana pemrosesan dilakukan sangat memengaruhi biaya, latensi, dan kompleksitas.

- **Edge (di perangkat ESP32-S3)**
  - Jika dipakai: verifikasi sidik jari dan wajah dilakukan di perangkat; kirim hanya hasil (JSON kecil).
  - Pertimbangan: hemat bandwidth, respons cepat, bisa offline, privasi lebih baik.
  - Risiko: CPU/ram terbatas, model ML kecil, update firmware sulit, akurasi wajah terbatas, baterai boros saat inferensi.

- **Fog (gateway lokal, misalnya Raspberry Pi di lab)**
  - Jika dipakai: perangkat kirim data mentah/terkompresi ke gateway; gateway jalankan pencocokan wajah dan liveness.
  - Pertimbangan: beban perangkat ringan, latensi rendah (LAN), kontrol data lokal, mudah update model.
  - Risiko: butuh perangkat tambahan (biaya/anggaran), gateway jadi single point of failure, maintenance lokal.

- **Cloud (server/broker cloud)**
  - Jika dipakai: perangkat kirim data/foto ke cloud; cloud proses dan simpan.
  - Pertimbangan: skalabilitas, model besar, akses dari mana saja, backup mudah.
  - Risiko: latensi, ketergantungan internet, biaya, privasi, butuh fallback offline.

Tabel singkat:

| Arsitektur | Latensi | Biaya | Offline | Privasi | Kompleksitas |
| --- | --- | --- | --- | --- | --- |
| Edge | Rendah | Rendah | Ya | Tinggi | Tinggi (model) |
| Fog | Rendah | Sedang | Sebagian | Tinggi | Sedang |
| Cloud | Tinggi | Bisa tinggi | Tidak | Rendah | Rendah (perangkat) |

Rekomendasi awal: fog (gateway lokal) untuk pencocokan wajah + liveness, edge untuk sidik jari dan pengiriman data, cloud hanya untuk penyimpanan/audit. Jika anggaran mepet, pakai edge penuh untuk MVP.

### Alur proses sistem (end-to-end)

1. Trigger: tombol/PIR membangunkan perangkat dari deep sleep.
2. Baca sidik jari → dapat user_id atau gagal.
3. Ambil 3-5 frame kamera.
4. Kirim frame + user_id ke gateway/cloud (atau proses di edge).
5. Cocokkan wajah + liveness (jika dipakai).
6. Keputusan: hadir / ditolak.
7. Simpan absensi (lokal sementara jika offline) dan kirim ke server.
8. Tampilkan status di LCD/LED, bunyikan buzzer jika gagal.
9. Kembali ke deep sleep.

Catatan proses:
- Timeout setiap tahap agar tidak hang.
- Retry dengan backoff saat koneksi putus.
- Log status error ke server saat sensor gagal.
- Sinkronisasi waktu (NTP) agar timestamp valid.

### Pertimbangan lain

- **Privasi data biometrik**: simpan template, bukan foto mentah; enkripsi saat transit (TLS) dan saat simpan.
- **Kapasitas modul fingerprint**: cek max user (misal 100-1000) dan waktu pencarian.
- **Pencahayaan**: kamera butuh pencahayaan cukup; sediakan LED IR/white.
- **Posisi kamera**: hindari backlight; uji beberapa sudut.
- **Keamanan fisik**: casing kunci, cegah tampering (sensor tidak mudah dilepas).
- **Audit**: simpan log kehadiran + foto bukti (opsional) dengan retensi terbatas.
- **Skalabilitas**: jika banyak perangkat, gunakan broker MQTT dengan QoS dan topic per device.
- **Biaya operasional**: hosting, storage foto, bandwidth.
- **Uji gangguan**: cabut WiFi/server, matikan sensor, cek recovery.

### Referensi proyek terkait (serupa)

- **Portable Dual-Verification Biometric Attendance System (ESP32-CAM + fingerprint, ML facial recognition, cloud sync, mobile app)** — Springer, 2025. https://link.springer.com/chapter/10.1007/978-981-96-2721-9_41
- **Sistem Presensi Face Recognition dan Fingerprint Berbasis IoT + Website (ESP32-CAM, FOMO deep learning, BiMBA AIUEO Cibinong)** — Prosiding PNJ, 2024. https://prosiding.pnj.ac.id/index.php/sniv/article/download/2210/1413/8732
- **Multimodal Attendance System (RFID + face + fingerprint + GSM, ESP32, AS608, ESP32-CAM, SIM800L)** — IJISRT, 2025. https://www.ijisrt.com/assets/upload/files/IJISRT25AUG720.pdf
- **Staff Attendance System (fingerprint + ESP32, studi kasus LPK Nishida Group Indonesia)** — JAIEA, 2026. https://ioinformatic.org/index.php/JAIEA/article/download/2879/1951/8698
- **Fingerprint-Based Attendance System (AS608 + ESP32, cloud Node.js/Next.js, >150 users)** — FUOYE Journal of Engineering, 2026. https://journal.engineering.fuoye.edu.ng/index.php/engineer/article/download/1449/834
- **Employee Presence System (fingerprint + face ID, NodeMCU/ESP8266, Python OpenCV)** — JIST, 2023. https://jist.publikasiindonesia.id/index.php/jist/article/download/795/1385/7682
- **Smart Attendance System (R307 fingerprint + ESP32, XAMPP, web interface)** — Cureus J Comput Sci, 2024. https://assets.cureusjournals.com/artifacts/upload/original_article/pdf/164/20241122-147247-9t6v89.pdf
- **Sistem Absensi IoT Berbasis ESP32-CAM dan Face Recognition (Program Makan Bergizi Sekolah)** — JITET, 2026. https://journal.eng.unila.ac.id/index.php/jitet/article/view/8398
- **Facial Recognition Attendance System (OpenCV, Python, real-time)** — IEEE, 2023. https://ieeexplore.ieee.org/document/10201761

### Manajemen daya (power & sleep)

Sistem sebaiknya punya manajemen daya, terutama jika berbasis baterai.

**State daya:**
- **Deep sleep (default):** MCU + periferal mati; hanya RTC/ULP atau interrupt eksternal yang bisa membangunkan. Konsumsi sangat rendah (µA).
- **Light sleep/idle:** CPU pause, periferal aktif; wake lebih cepat, konsumsi lebih tinggi.
- **Active:** operasi penuh saat check-in (baca sensor, frame kamera, komunikasi).

**Kapan ON (active):**
- Wake trigger: tombol, PIR/motion, atau timer RTC.
- Jendela aktif: baca sidik jari → ambil frame → verifikasi → kirim data → tampil status → (opsional) delay singkat untuk feedback pengguna.
- Target: beberapa detik per check-in, lalu kembali sleep.

**Kapan OFF (sleep):**
- Setelah check-in selesai (sukses/gagal) + grace period (mis. 5–10 s).
- Tidak ada gerakan selama N menit.
- Baterai rendah → paksa sleep + kirim alert.

**Sumber wake:**
- Interrupt eksternal (tombol/PIR) untuk respons cepat.
- Timer RTC untuk heartbeat/status berkala (mis. tiap 60 s) atau sinkronisasi.
- Touch sensor (jika didukung) sebagai wake hemat daya.

**Kontrol periferal:**
- Power-gate kamera, sensor fingerprint, backlight via GPIO/MOSFET; aktifkan hanya saat jendela aktif.
- Matikan WiFi/BT saat tidak transmit; gunakan modem sleep antar paket.
- Turunkan clock CPU saat tugas non-kritis.

**Baterai & keselamatan:**
- Pantau tegangan baterai; peringatan di threshold; shutdown aman untuk hindari deep discharge.
- Gunakan modul charger dengan proteksi (Li-ion) dan tangani brown-out reset.

**Catatan praktis:**
- Jika sumber daya dari USB (mains), sleep kurang kritis tapi tetap baik untuk umur perangkat.
- Jika baterai, deep sleep antar check-in adalah kunci; pass-by face (kamera selalu on) bertentangan dengan deep sleep → gunakan wake via PIR + jendela aktif singkat.

**Perkiraan beban daya (estimasi, aktif):**
- ESP32-S3 (WiFi TX): ~200–300 mA
- Sensor fingerprint: ~50–80 mA saat scan
- Kamera OV2640: ~100–150 mA
- PIR: ~0.1–0.5 mA
- Buzzer: ~20 mA saat bunyi
- LCD/OLED: ~20–50 mA
- Puncak total: ~400–500 mA (USB 5 V / power bank cukup)

**Stabilisasi catu daya:**
- Jika pakai baterai Li-ion 3.7 V, gunakan modul charger+proteksi (TP4056) dan regulator 3.3 V; perhatikan dropout LDO (AMS1117 ~1 V) → saat baterai rendah (3.0 V) tegangan bisa kurang. Solusi: boost ke 5 V lalu regulator onboard, atau modul dengan output 3.3 V stabil (buck-boost).
- Beri kapasitor dekupling (mis. 100 µF) dekat sensor/kamera untuk lonjakan arus.
- Pisahkan rail power untuk kamera jika perlu; pastikan ground bersama.
- Jika memakai relay 220 V, gunakan catu daya terpisah/terisolasi dan ikuti checklist keselamatan.

### Hysteresis & PIR (opsional)

#### Apa itu flapping?

Flapping = kondisi ON/OFF yang berubah-ubah sangat cepat karena nilai berada tepat di sekitar satu ambang (threshold). Contoh: baterai 20%, sensor gerak yang noise, atau skor wajah 0.70 yang naik-turun.

Akibatnya:
- Alert/buzzer nyala-mati-nyala berulang.
- Perangkat wake-sleep-wake berulang (boros daya).
- Log absensi bisa duplikat/gagal.
- Aktuator (relay/heater) cepat rusak.

#### Sederhana: hanya ON dan OFF

Hysteresis = **dua ambang berbeda**: **ON di 20**, **OFF di 25**. Di antara 20–25 (zona mati) state **tidak berubah**.

| Nilai | State | Kenapa |
| --- | --- | --- |
| 18 | ON | ≤20 → nyala |
| 22 | ON | zona mati, tetap |
| 24 | ON | zona mati, tetap |
| 26 | OFF | ≥25 → mati |
| 24 | OFF | zona mati, tetap |
| 19 | ON | ≤20 → nyala lagi |

Satu ambang saja (mis. 25): 24.9 ON, 25.1 OFF, 24.9 ON → flapping. Dua ambang (20/25) → tidak flapping.

**Ringkasnya:** hysteresis = *state locking* — di zona mati (20–25) state **dikunci** (tetap ON atau OFF sesuai state terakhir), tidak berubah meskipun nilai naik-turun.

#### Apa itu hysteresis?

Hysteresis = memakai **dua ambang berbeda** untuk menyalakan dan mematikan, dengan **zona mati (deadband)** di antaranya. Keputusan tidak hanya lihat nilai saat ini, tapi juga **arah perubahan** (naik atau turun).

Analogi sederhana: termostat ruangan.
- Heater **nyala** kalau suhu ≤ 20°C.
- Heater **mati** kalau suhu ≥ 22°C.
- Di antara 20–22°C (zona mati) heater **tidak berubah state**.
Jadi di suhu 21°C, heater tetap pada state terakhirnya (nyala atau mati), tidak bolak-balik.

#### Contoh angka: baterai

Tanpa hysteresis (satu ambang 20%):
- 20.1% → OK
- 19.9% → ALERT
- 20.1% → OK
- 19.9% → ALERT (flapping)

Dengan hysteresis (alert nyala 20%, mati 25%):
- 19.9% → ALERT nyala
- 20.5% → tetap ALERT (belum ≥25%)
- 24.9% → tetap ALERT
- 25.1% → ALERT mati
→ Tidak flapping.

#### Contoh PIR/wake

- Bangun (ON) jika gerakan terdeteksi ≥ 3 detik.
- Tidur (OFF) hanya jika tidak ada gerakan ≥ 60 detik.
- Gerakan singkat (<3 detik) diabaikan → tidak wake.
- Setelah wake, tidak langsung sleep karena gerakan sebentar.

#### Contoh biometrik (face)
- Auto-accept jika skor ≥ 0.85.
- Auto-reject jika skor ≤ 0.60.
- 0.60–0.85 = "ragu" → minta fingerprint/manual, bukan auto accept/reject.
- Tidak bolak-balik accept/reject di skor 0.70.

#### Contoh aktuator (relay/heater)
- Heater nyala di 20°C, mati di 22°C.
- Di 21°C state tidak berubah (zona mati).
- Mencegah relay cepat rusak karena switching berulang.

#### Cara implementasi sederhana

- Simpan state terakhir (mis. `isAlert`, `isAwake`).
- Saat cek nilai:
  - Jika state OFF dan nilai ≤ ambang_nyala → set ON.
  - Jika state ON dan nilai ≥ ambang_mati → set OFF.
  - Selain itu → tetap state sekarang.
- Pilih deadband (selisih ambang nyala/mati) sesuai noise sensor dan kebutuhan.
- Untuk sensor analog, tambahkan filter (moving average) sebelum threshold.

#### Catatan
- Hysteresis adalah **software**, bukan hardware baru.
- **PIR (sensor gerak)** adalah hardware opsional untuk wake berbasis gerakan. Bukan wajib; bisa diganti tombol, timer RTC, atau deteksi gerak via kamera (lebih boros daya).
- Jika memakai PIR: tambahkan ke daftar komponen (biaya kecil) dan power-gate agar hemat daya.

### Pass-by face recognition (fallback untuk "lupa absen")

Face recognition saat pengguna lewat kamera bisa dipakai sebagai fallback, tetapi data pass-by sering lemah untuk ML. Penanganan:

- **Ambang kepercayaan (threshold):** auto-log hanya jika similarity ≥ threshold tinggi (mis. ≥0.85). Di bawahnya → jangan auto-log; minta fingerprint atau cek manual.
- **Multi-frame voting:** ambil 3–5 frame; butuh mayoritas cocok sebelum log. Mengurangi error satu frame.
- **Liveness gate:** minimal challenge-response (kedip/gerak kepala) sebelum accept; tolak foto/video statis.
- **Fallback manual:** jika wajah gagal/ragu → prompt fingerprint atau verifikasi admin.
- **Human-in-the-loop:** kasus borderline masuk antrian review dashboard, bukan auto-accept.
- **Batas waktu/lokasi:** hanya izinkan check-in pass-by dalam jendela waktu (mis. ±10 menit jadwal) dan lokasi terdaftar.
- **Audit trail:** simpan frame + skor kepercayaan untuk review; admin bisa koreksi log salah.

### Open questions (dengan keputusan arsitektur)

- Cocokkan wajah di perangkat (edge) atau di server? → **Keputusan**: fog (gateway lokal) untuk pencocokan wajah + liveness; edge untuk sidik jari; cloud untuk penyimpanan/audit. Edge penuh jika anggaran mepet.
- Butuh liveness detection (anti foto) atau cukup verifikasi? → **Keputusan**: MVP tanpa liveness; tambah challenge-response (kedip) sebelum demo final; ML server sebagai nilai plus.
- Arsitektur data: edge vs fog vs cloud? → **Keputusan**: hybrid (edge+fog+cloud) seperti di atas; offline buffer di SPIFFS.
- Berapa kapasitas sidik jari yang didukung modul? → cek spesifikasi R307/AS608 (mis. 100-1000 template) dan waktu pencarian.
- Apakah perlu mode offline penuh (tanpa server)? → **Keputusan**: tidak penuh; simpan sementara dan sinkron saat online.
- Threshold wajah (FAR/FRR) berapa? → uji dengan beberapa orang dan kondisi cahaya.
- Retensi foto bukti berapa lama? → tetapkan kebijakan (mis. 30 hari) untuk privasi.