# Biometrik Tunggal — Hanya Sidik Jari vs Hanya Wajah

Catatan perbandingan jika sistem hanya memakai satu modalitas (bukan keduanya).

## Hanya Sidik Jari (Fingerprint Only)

### Sensor yang dibutuhkan

- Sensor fingerprint (R307/AS608) via UART.
- ESP32-S3, buzzer/LED, LCD/OLED (opsional).
- Tidak butuh kamera (lebih hemat biaya/daya).

### Alur kerja

1. Pengguna tempel jari ke sensor.
2. ESP32 baca template → cocokkan dengan database lokal sensor.
3. Jika cocok: kirim JSON (user_id, timestamp, status) ke server/broker.
4. Jika gagal: bunyikan buzzer, tampilkan status gagal.
5. Kembali ke deep sleep.

### Kelebihan

- Cepat (1–2 detik), UX sederhana.
- Akurasi tinggi, false accept rendah (jika sensor bagus).
- Hemat daya dan bandwidth (tanpa gambar).
- Tidak tergantung pencahayaan.

### Kekurangan / risiko

- Rentan spoofing (sidik jari palsu, sidik jari pengguna lain yang disalin).
- Buddy punching: orang lain memakai jari pengguna (jika dipaksa/dibantu).
- Gagal pada jari basah/kotor/luka.
- Tidak ada bukti visual untuk audit.
- Kapasitas template terbatas (tergantung modul).

### Cocok untuk

- Lingkungan dengan risiko kecurangan rendah.
- Demo/MVP cepat, anggaran terbatas.

## Hanya Pengenalan Wajah (Face Recognition Only)

### Sensor yang dibutuhkan

- Modul kamera (OV2640/ESP32-CAM) + pencahayaan (LED/IR).
- ESP32-S3 (edge) atau gateway/server untuk pencocokan.
- Tidak butuh sensor fingerprint.

### Alur kerja

1. Trigger (tombol/PIR) membangunkan perangkat.
2. Kamera ambil 1–N frame wajah.
3. Ekstrak fitur (embedding) → cocokkan dengan database.
4. Jika cocok: kirim JSON (user_id, timestamp, status, opsional foto bukti).
5. Jika gagal: bunyikan buzzer, tampilkan status gagal.
6. Kembali ke deep sleep.

### Kelebihan

- Kontakless (higienis, cepat untuk banyak orang).
- Ada bukti visual (foto) untuk audit.
- Sulit ditipu jika ada liveness (blink/head pose).
- Kapasitas pengguna lebih besar (server-side).

### Kekurangan / risiko

- Sangat tergantung pencahayaan dan sudut kamera.
- Rentan spoofing (foto/video) tanpa liveness.
- Butuh komputasi lebih berat (edge/server).
- Privasi: foto wajah adalah data biometrik sensitif.
- Konsumsi daya lebih tinggi (kamera + inferensi).

### Cocok untuk

- Tempat dengan banyak pengguna (kelas besar).
- Sistem yang butuh audit visual.
- Jika liveness bisa diimplementasikan.

## Ringkasan perbandingan

| Aspek | Hanya Sidik Jari | Hanya Wajah |
| --- | --- | --- |
| Biaya | Lebih rendah | Lebih tinggi (kamera + pencahayaan) |
| Kecepatan check-in | Cepat | Sedang (ambil frame + proses) |
| Daya | Rendah | Lebih tinggi |
| Bukti audit | Tidak ada | Ada (foto) |
| Risiko spoofing | Sedang (sidik palsu) | Tinggi tanpa liveness |
| Ketergantungan lingkungan | Rendah | Tinggi (cahaya/sudut) |
| Privasi | Lebih rendah | Lebih tinggi (foto wajah) |

## Rekomendasi

- Untuk MVP/demo: **hanya sidik jari** (lebih sederhana, andal).
- Untuk nilai plus/keamanan: tambah **verifikasi wajah** (dual) atau liveness.
- Jika memilih satu, pilih berdasarkan prioritas: kecepatan/biaya → sidik jari; audit/anti-spoofing (dengan liveness) → wajah.

## Tambahan: pendekatan Proposal v2 (dual biometrik)

Proposal v2 (`drafts/proposal_v2.md`) tidak memilih satu modalitas. Sistem memakai verifikasi ganda (dual):

- Sidik jari (sensor R503) menjadi verifikasi utama (wajib).
- Wajah menjadi verifikasi lanjutan, dengan passive liveness (analisis frame tanpa tantangan kedip/mulut).
- Jika sidik jari gagal 3 kali, sistem beralih ke mode face-only (pencocokan 1:N dengan ambang lebih ketat + selisih skor kandidat).
- Pass-by face recognition (fallback "lupa absen") hanya auto-log jika skor kepercayaan tinggi (≥0,85); skor 0,60–0,85 ditahan untuk verifikasi manual; ≤0,60 ditolak.
- Multi-frame voting (3–5 frame) dan audit trail (frame + skor) dipakai untuk mengurangi error.

Sensor R503: kapasitif, 3,3V TTL UART, ulir M25, 200 slot, konektor 6-pin 1,0 mm, Ring LED RGB. Varian yang dipilih: 3,3V, M25, 200 slot; hindari varian 5V/M22/150/1500.