# Guide v2 — Offline Fingerprint Storage and SD Card Notes

Status: diterapkan pada `proposal_v2.md` dan `rab_v2.md` untuk arsitektur **ESP32-S3 DevKit (lab) + ESP32-CAM OV2640 (modul kamera UART)**. Tahap ini tidak memakai SD card, RTC, maupun PCF8574. LDR dan buzzer tidak digunakan.

## Arah desain saat ini

Gunakan mode offline **sidik jari saja**. Scan yang dilakukan saat offline disimpan sebagai `pending` di ESP32-S3. Setelah perangkat kembali online, server mencatatnya untuk ditinjau admin. Jangan mencoba menjalankan verifikasi wajah secara offline di ESP32.

Hardware saat ini: **ESP32-S3 DevKit (lab)** sebagai pengendali utama, **ESP32-CAM (OV2640 onboard) + shield ESP32-CAM-MB** sebagai modul kamera UART khusus (4 kabel: `5V`, `GND`, `TX`, `RX`; WiFi di ESP32-CAM dimatikan), sensor sidik jari **AS608**, **OLED 0.96"**, 2 push button, dan 1 LED yang terhubung langsung ke GPIO ESP32-S3. Slot microSD onboard pada ESP32-CAM dibiarkan kosong. PCF8574, LDR, dan buzzer tidak masuk tahap ini.

## Di mana data sidik jari disimpan

Template sidik jari disimpan **di dalam memori internal sensor AS608**, bukan di ESP32-S3, ESP32-CAM, maupun SD card.

| Komponen | Apa yang disimpan | Peran |
| --- | --- | --- |
| Sensor AS608 | Template sidik jari yang sudah didaftarkan | Mencocokkan sidik jari secara lokal dan mengembalikan nomor slot (`slot_id`). |
| ESP32-S3 DevKit | Cache slot-ke-dosen, antrean pending, pengaturan di LittleFS internal | MCU utama: berkomunikasi dengan AS608, OLED, tombol, LED, WiFi/API, serta meminta frame JPEG dari ESP32-CAM lewat UART. |
| ESP32-CAM (OV2640) | Tidak ada penyimpanan permanen | Modul kamera UART khusus (WiFi mati); memotret JPEG saat diperintah dan mengirim byte ke ESP32-S3. |
| Slot microSD onboard (ESP32-CAM) | Tidak digunakan pada tahap ini | Dibiarkan kosong. Pin SD mencakup `GPIO 2, 4, 12, 13, 14, 15`; `GPIO 13/14` dipakai untuk UART ke ESP32-S3 dan `GPIO 12` dibiarkan kosong. |

MCU hanya mengirim perintah pencarian ke AS608 dan menerima nomor slot yang cocok. Proses pencocokan sidik jari tetap berada di dalam sensor.

## Alur sidik jari offline

1. Dosen menekan tombol **MASUK** atau **KELUAR**.
2. AS608 memindai dan mencocokkan sidik jari secara lokal.
3. Sensor mengembalikan nomor slot (`slot_id`) ke ESP32-S3.
4. ESP32-S3 mencari slot tersebut di cache pengguna lokal (LittleFS).
5. Perangkat menyimpan event sebagai `pending`.
6. OLED menampilkan nama dosen dan pesan *"Tersimpan offline"*.
7. LED memberi sinyal berbeda dari sukses online.
8. Saat perangkat kembali online, antrean event pending diunggah ke server.
9. Server mencatat setiap event sebagai `pending_review` untuk ditinjau admin.

Pengecekan anti-dobel lokal tetap bisa berjalan offline. Aturan 4 menit tetap berlaku jika jam perangkat valid.

## Verifikasi wajah pada mode offline

ESP32-CAM tidak mampu menjalankan *face recognition* dan *passive liveness*. Mode offline hanya memakai sidik jari, tidak menyimpan foto, dan menandai event untuk ditinjau admin.

Ada dua opsi terkait bukti wajah saat offline:

- **Sidik jari saja saat offline, tanpa foto.** Sederhana dan hemat biaya. Dashboard menandai event sebagai `pending_review`.
- **Simpan foto wajah ke SD card.** Unggah foto saat online lalu biarkan server memverifikasi. Bukti lebih kuat, tetapi membutuhkan penyimpanan lebih besar dan skema pin baru.

## Peran SD card

- ESP32-CAM memiliki slot microSD bawaan, tetapi tahap ini tidak memakainya.
- Pin SD bentrok dengan pemetaan pin aktif: slot SD memakai `GPIO 2, 4, 12, 13, 14, 15`. `GPIO 2, 4, 13, 14, 15` sudah terkait fungsi lain (UART ke ESP32-S3, flash LED, dll.) dan `GPIO 12` dibiarkan kosong karena pin strapping flash. Mengaktifkan SD akan menimbulkan konflik.
- Antrean offline disimpan di LittleFS internal ESP32-S3. Tidak ada foto yang disimpan saat offline.
- Pada tahap lanjutan, microSD bisa dipakai untuk foto wajah offline atau log yang lebih panjang, tetapi memerlukan skema pin dan pengujian baru.
- AS608 tetap membutuhkan memori internalnya sendiri untuk pencocokan. SD card tidak bisa menggantikan memori template sensor. Beberapa sensor mendukung cadangan/unggah template, tetapi pencocokan normal tetap di memori internal sensor.

Memasang microSD ke ESP32-CAM bukan bagian dari tahap ini. Biarkan slot kosong.

## Catatan penyimpanan dan waktu

- ESP32-S3 memiliki flash internal (partisi LittleFS direncanakan **1–1,5 MB**; ukuran final ditetapkan setelah ukuran firmware diketahui).
- Satu event JSON berukuran sekitar **200–500 byte**. Sekitar 1.000 event membutuhkan 0,2–0,5 MB. Dengan overhead filesystem, 1 MB cukup untuk sekitar 1.700–2.600 event; 1–1,5 MB cukup untuk sekitar **1.700–3.900 event**, atau sekitar **17–39 hari** pada 100 event/hari.
- Foto membutuhkan ruang jauh lebih besar. Satu JPEG bisa berukuran 20–50 KB, sehingga 1.000 foto butuh 20–50 MB dan memerlukan SD card.
- Jam internal ESP32-S3 tetap menjaga waktu selama WiFi mati selama daya USB tetap menyala.
- Jika listrik stopkontak berisiko padam, pertimbangkan menambah **RTC DS3231** dengan baterai koin pada tahap lanjutan.
- Tanpa RTC, event setelah listrik padam memerlukan timestamp dari server dan penanda *"waktu tidak pasti"*.
- ESP32-S3 (WiFi), ESP32-CAM (kamera), dan AS608 dapat menarik arus puncak besar secara bersamaan. Gunakan adaptor `5V 2A` dan kabel pendek yang bagus.

## Aturan sinkronisasi

- Beri setiap event `event_id` yang unik.
- Simpan event secara lokal terlebih dahulu sebelum mengirimnya.
- Unggah event pending secara batch saat online.
- Server menolak duplikat berdasarkan `event_id`.
- Hapus event dari perangkat hanya setelah menerima konfirmasi dari server.
- Jika antrean penuh, tampilkan error. Jangan menghapus data lama secara diam-diam.
- Pendaftaran (*enrollment*) tetap **online-only**. Jangan menambah atau menghapus data dosen saat offline.

## Catatan hardware dan anggaran

- Implementasi saat ini tidak membutuhkan SD card, RTC, maupun PCF8574. Antrean offline memakai LittleFS di flash internal ESP32-S3.
- PCF8574, PIR, LED putih eksternal 5 V, LDR, ADS1115, dan buzzer tidak dipakai pada tahap ini:
  - **PIR** tidak diperlukan karena tombol fisik MASUK/KELUAR sudah menangani *wake* dan perangkat memakai adaptor dinding `5V 2A`.
  - **LED putih 5 V** tidak diperlukan karena ESP32-CAM sudah punya Flash LED onboard (`GPIO 4`) dan penempatan di lobby membantu pencahayaan.
- Board utama: **ESP32-S3 DevKit** dari lab (`Rp0`), sesuai `format.md`.
- Modul kamera: **ESP32-CAM OV2640 + shield ESP32-CAM-MB** (`Rp31.700`), terhubung lewat UART 4 kabel.
- Komponen wajib: **Rp296.700** (casan USB Type-C `5V 2A` sudah tersedia di lab, `Rp0`). Dengan ongkos kirim `Rp20.000`, total menjadi **Rp316.700** — di bawah batas `Rp400.000` dengan sisa **Rp83.300**.
- Komponen opsional: **Rp30.000** (paket baterai TP4056 + Li-ion berproteksi + holder + sakelar saja). Dengan paket baterai, total menjadi sekitar **Rp346.700** *(belum termasuk modul boost 5 V)*.
- microSD card dan RTC DS3231 tetap opsional untuk tahap lanjutan (tidak masuk `rab_v2.md`).
- Catatan sensor: tanpa LDR, sistem memakai sidik jari dan kamera sebagai dua sensor. Konfirmasikan ke dosen/asisten apakah ini memenuhi syarat *"dua sensor dengan besaran berbeda"*.

## Keputusan

Sudah diputuskan untuk tahap ini:

- Board utama: **ESP32-S3 DevKit (lab)** + **ESP32-CAM OV2640** sebagai modul kamera UART; tanpa PCF8574.
- Opsi Plan B: **Raspberry Pi 4/5** (aset kampus) dapat menggantikan ESP32-S3 dengan **BOM yang sama persis** (`ESP32-CAM + shield MB` lewat USB Pi, `AS608`, `OLED 0.96"`, tombol, LED), menjalankan ML lokal tanpa laptop terpisah (memerlukan adaptor bawaan Pi `5V 3A/5A` dan microSD OS; listrik *always-on*).
- Mode offline: sidik jari saja, tanpa foto wajah offline.
- LDR dan buzzer tidak digunakan.
- Antrean dan cache slot di LittleFS internal; tanpa SD card; slot SD onboard ESP32-CAM dibiarkan kosong.
- Event offline ditandai `pending` / `pending_review` dan ditinjau saat online.
- Tanpa RTC pada tahap ini; waktu disinkronkan saat online dan waktu yang tidak pasti diberi penanda.

Masih terbuka untuk tahap lanjutan:

- Apakah absensi sidik jari offline langsung dihitung sebagai kehadiran sementara (*provisional*) atau harus menunggu persetujuan admin?
- Apakah tahap lanjutan membutuhkan foto wajah di SD card atau modul RTC?

---

## FAQ

### 1. Bagaimana koneksi ESP32-S3 ke ESP32-CAM (Plan A), pin apa yang dipakai, dan apakah cukup?

Kamera OV2640 sudah terhubung secara internal di PCB ESP32-CAM (SCCB + DVP). ESP32-CAM tidak disambungkan sebagai sensor kamera mentah, melainkan sebagai **modul kamera UART** dengan WiFi dimatikan. ESP32-S3 mengirim perintah `CAPTURE`, lalu ESP32-CAM memotret dan mengirim byte JPEG kembali lewat **4 kabel**:

| ESP32-S3 DevKit | Arah | ESP32-CAM | Fungsi |
| --- | --- | --- | --- |
| `5V` | → | `5V` | Daya 5 V bersama (dari adaptor `5V 2A`) |
| `GND` | — | `GND` | Ground bersama |
| `GPIO 10` (TX) | → | `GPIO 14` (RX) | Perintah dari S3 (`CAPTURE`, dll.), logika 3,3 V |
| `GPIO 11` (RX) | ← | `GPIO 13` (TX) | Data byte JPEG kembali ke S3, logika 3,3 V |

- **Kenapa `GPIO 14/13`?** Agar kabel tidak perlu dilepas saat upload firmware ESP32-CAM lewat shield USB ESP32-CAM-MB (yang memakai `GPIO 1/3`).
- **Apakah cukup?**
  - **Pin ESP32-S3:** Cukup. Total seluruh proyek hanya memakai **9 GPIO** (`6, 8, 9, 10, 11, 14, 15, 17, 18`), tersisa **±14–18 GPIO bebas**.
  - **Pin ESP32-CAM:** Cukup selama slot microSD **dibiarkan kosong** (pin SD bentrok dengan `GPIO 13/14`).
  - **Kecepatan & daya:** JPEG (~20–50 KB) dikirim pada target `921600` bps dan wajib diuji lebih awal (cek header panjang byte + checksum). Gunakan adaptor `5V 2A` agar tidak *brownout*.

Sumber: `drafts/proposal_v2.md` (bagian 3.3, 4.2, 7.1), `notes/wiring.md`.

### 2. Bagaimana koneksi Raspberry Pi 4/5 ke ESP32-CAM (Plan B), port/pin apa yang dipakai, dan apakah cukup?

Pada Plan B, **tidak ada kabel jumper** antara Raspberry Pi dan ESP32-CAM. Biarkan ESP32-CAM terpasang pada **shield USB ESP32-CAM-MB (CH340)**, lalu colokkan langsung ke **port USB Raspberry Pi** memakai kabel Micro-USB.

- **Port:** Terbaca di Linux sebagai `/dev/ttyUSB0`. Satu kabel USB menyalurkan **daya 5 V sekaligus data JPEG**.
- **Pin GPIO yang dipakai ESP32-CAM:** **0 pin GPIO** di header 40-pin Raspberry Pi.
- **Apakah cukup?** **Ya.** Hanya memakai 1 port USB, sementara komponen lainnya hanya memakai **7 pin GPIO sinyal** (`2, 3, 14, 15, 17, 22, 27`). Pastikan saja unit pinjaman Pi kampus menyertakan adaptor bawaan (`5V 3A` untuk Pi 4 / `5V 5A` untuk Pi 5) dan microSD OS.

Sumber: `drafts/proposal_v2.md` (bagian 4.4), `drafts/rab_v2.md` (tabel Plan B), `notes/wiring.md` (bagian Plan B).

### 3. Bagaimana koneksi ESP32-S3 ke sensor sidik jari AS608/R307 (Plan A), pin apa yang dipakai, dan apakah cukup?

AS608/R307 adalah modul biometrik mandiri yang berkomunikasi via **UART2**. Template sidik jari disimpan dan dicocokkan langsung di dalam memori sensor (< 1 detik); ESP32-S3 hanya mengirim perintah pencarian dan menerima `slot_id`.

| ESP32-S3 DevKit | Arah | AS608 / R307 | Fungsi |
| --- | --- | --- | --- |
| `5V` (rel 5 V) | → | `VCC` | Daya **5 V** (jangan dari pin `3V3`) |
| `GND` | — | `GND` | Ground bersama |
| `GPIO 17` (UART2 TX) | → | `RX` | Perintah dari ESP32-S3 |
| `GPIO 18` (UART2 RX) | ← | `TX` | Balasan (`slot_id`, status) dari AS608 |

- **Peringatan wajib:** Pasang kapasitor dekopling `100 nF` dekat VCC AS608, dan **ukur tegangan pin `TX` AS608 dengan multimeter** saat diberi daya 5 V. Pastikan keluarannya **3,3 V** sebelum dihubungkan ke `GPIO 18` (tambahkan level shifter/pembagi tegangan jika 5 V).
- **Apakah cukup?** **Ya**, selama membeli varian **minimal 200 slot** (umumnya AS608 162–300 slot, R307 hingga 1.000 slot) untuk ±50 dosen × 2 jari (~100 slot).

Sumber: `drafts/proposal_v2.md` (bagian 3.2, 4.2, 7.1, 8), `drafts/rab_v2.md`, `notes/wiring.md`.

### 4. Bagaimana koneksi Raspberry Pi 4/5 ke sensor sidik jari AS608/R307 (Plan B), pin apa yang dipakai, dan apakah cukup?

Berbeda dari ESP32-CAM yang lewat USB, AS608 disambungkan langsung ke header 40-pin Raspberry Pi melalui UART hardware (`/dev/serial0`):

| Pin Fisik Pi | BCM GPIO | Arah | AS608 / R307 |
| --- | --- | --- | --- |
| Pin 2 | `5V` | → | `VCC` |
| Pin 6 | `GND` | — | `GND` |
| Pin 8 | `GPIO 14 (TXD)` | → | `RX` |
| Pin 10 | `GPIO 15 (RXD)` | ← | `TX` |

- **2 langkah wajib sebelum dijalankan:**
  1. Pastikan tegangan `TX` AS608 = **3,3 V** (pin GPIO Raspberry Pi **tidak toleran 5 V**).
  2. Matikan *serial login console* pada `/dev/serial0` lewat `raspi-config` agar tidak bentrok dengan komunikasi AS608.
- **Apakah cukup?** **Ya.** Hanya memakai 2 pin UART sinyal (`GPIO 14/15`) + `5V`/`GND`, dan kapasitas/kecepatan pencocokan tetap sama seperti Plan A.

Sumber: `drafts/proposal_v2.md` (bagian 4.4), `notes/wiring.md` (bagian Plan B).

### 5. Apakah perlu SD card untuk menghubungkan sensor sidik jari ke Raspberry Pi?

**Tidak.** Sensor sidik jari (AS608/R307) **tidak membutuhkan SD card**, baik pada Plan A maupun Plan B. Template sidik jari disimpan dan dicocokkan langsung di dalam memori internal modul AS608.

Yang **membutuhkan microSD** pada Plan B hanyalah **Raspberry Pi itu sendiri** untuk menjalankan sistem operasi Linux (OS), dan idealnya sudah termasuk dalam paket pinjaman Pi kampus (`Rp0`). Sementara itu, slot microSD pada ESP32-CAM tetap **dibiarkan kosong** pada tahap ini.

### 6. Bagaimana distribusi daya dan catu daya keseluruhan untuk MCU / SBC?

- **Plan A (ESP32-S3 DevKit):**
  - Stopkontak 220 V → **adaptor/casan USB Type-C `5V 2A`** (tersedia di lab, `Rp0`) → rel **5 V** mencatu **ESP32-S3**, **ESP32-CAM**, dan **AS608** secara paralel.
  - Pin **`3V3` ESP32-S3** hanya mencatu **OLED 0.96"** (jangan mencatu AS608 dari `3V3`).
  - Semua **`GND` harus terhubung bersama**. Tambahkan kapasitor dekopling (`100 nF + 10–100 µF` di input 5 V; `100 nF` di dekat VCC AS608 dan OLED). Jangan mengandalkan port USB laptop saat uji beban penuh.
  - **Opsi baterai (`Rp30.000`, opsional):** Baterai Li-ion berproteksi + TP4056 berproteksi + holder + sakelar. Karena TP4056 mengeluarkan ~3,7 V, **perlu modul boost 5 V** (belum termasuk harga paket) atau *power bank* 5 V.
- **Plan B (Raspberry Pi 4/5):**
  - Adaptor lab `5V 2A` **tidak cukup**. Wajib memakai adaptor bawaan Pi (**`5V 3A`** untuk Pi 4 / **`5V 5A`** untuk Pi 5) dari pinjaman kampus.
  - **ESP32-CAM** mendapat daya dari port USB Pi, **AS608** dari Pin 2 (`5V`), dan **OLED** dari Pin 1 (`3,3V`).
  - Bersifat *always-on* (~3–8 W siaga, ~10–15 W puncak saat ML; tanpa *deep sleep*) dan butuh *clean shutdown* sebelum listrik dicabut agar microSD OS tidak korup.

Sumber: `drafts/proposal_v2.md` (bagian 4.3, 4.4, 5, 7.1), `drafts/rab_v2.md`, `notes/wiring.md`, `format.md`.

---

## Gap (Celah Rancangan & Dokumen)

Daftar celah berikut ditemukan dari perbandingan `drafts/proposal_v2.md`, `drafts/rab_v2.md`, `format.md`, `outline.md`, `notes/wiring.md`, dan `notes/kelompok.md`.

### A. Kepatuhan terhadap `format.md` (Syarat Minimum & Luaran Proposal)

1. **Masalah utama belum dipindahkan ke `proposal_v2.md`:** `format.md` (D.1 #1) mewajibkan penjelasan masalah dan siapa penggunanya. Kontennya sudah ada di `notes/masalah.md`, tetapi belum ada sub-bab khusus di `proposal_v2.md`.
2. **Diagram arsitektur visual belum ada di `proposal_v2.md`:** `format.md` (D.1 #3) mewajibkan diagram arsitektur dari perangkat sampai dashboard (termasuk server). Saat ini `proposal_v2.md` masih berupa teks saja (diagram blok baru ada di `notes/wiring.md`).
3. **Rancangan data & endpoint API/MQTT belum lengkap:** `format.md` (D.1 #5) mewajibkan contoh payload JSON, daftar lengkap endpoint HTTP/topik MQTT, dan arah datanya. `proposal_v2.md` baru mencantumkan satu endpoint (`POST /api/attendance/sync`) tanpa contoh JSON lengkap.
4. **Sub-bab keamanan eksplisit belum lengkap:** `format.md` (Tabel 1 & D.1 #6) mewajibkan kejelasan HTTPS/TLS + token, penyimpanan kredensial di NVS (bukan hardcode di GitHub), larangan `setInsecure()`/`curl -k`, larangan broker publik tanpa akun, dan hak akses pengiriman perintah.
5. **Pengukuran arus & estimasi umur baterai belum berisi angka:** `format.md` (Tabel 1) mewajibkan mode hemat daya disertai pengukuran arus dan perkiraan umur baterai. `proposal_v2.md` baru menulis *rencana* pengukuran tanpa estimasi mA aktif/deep sleep maupun hitungan umur baterai.
6. **Konfirmasi syarat "minimal 2 sensor dengan besaran berbeda":** Setelah LDR dihapus, sistem hanya memakai AS608 (sidik jari) dan OV2640 (kamera), yang sama-sama biometrik. Perlu konfirmasi ke dosen/asisten apakah ini memenuhi syarat (atau perlu menambah LDR).
7. **Jumlah anggota kelompok belum sinkron:** `format.md` menyebut *"Kelompok 3 orang per kelompok"*, sedangkan `proposal_v2.md` bagian 10, `outline.md`, dan `notes/kelompok.md` memakai struktur **6 orang**.
8. **Skema Fritzing & verifikasi pinout fisik belum selesai:** Gambar rangkaian Fritzing belum dibuat dan pinout fisik ESP32-S3 DevKit di lab (memastikan `GPIO 8, 9, 10, 11, 14, 15, 17, 18` tidak bentrok dengan PSRAM/RGB LED onboard) belum dicek langsung.

### B. Celah Teknis Hardware, Firmware & Komunikasi

9. **Detail protokol & baud rate belum lengkap:**
   - **ESP32-S3 ↔ ESP32-CAM (Plan A):** Target `921600` bps disebut, tetapi struktur frame (header panjang byte, checksum, timeout, retry) belum ditentukan.
   - **AS608 ↔ ESP32-S3 / Pi:** Baud rate serial AS608 (umumnya default 57600 bps) belum dicantumkan di `proposal_v2.md` maupun `notes/wiring.md`.
   - **ESP32-CAM ↔ Pi (Plan B):** Belum dijelaskan apakah firmware ESP32-CAM di Plan B tetap memakai `GPIO 13/14` atau langsung lewat UART0/CH340 (`GPIO 1/3`) di shield MB.
10. **Tegangan logika `TX` AS608 belum diuji:** Belum diukur dengan multimeter (apakah 3,3 V atau 5 V). Komponen *level shifter* / pembagi tegangan belum disiapkan di RAB sebagai cadangan jika ternyata 5 V.
11. **Modul boost 5 V belum masuk RAB opsi baterai:** Paket baterai opsional (`Rp30.000`) membutuhkan modul boost 5 V (atau power bank 5 V), tetapi part, tautan toko, dan harganya belum dicantumkan.
12. **Otomasi/notifikasi belum disorot eksplisit:** `format.md` Tabel 1 mewajibkan minimal satu aturan otomatis/notifikasi tanpa perintah manual. Fitur sudah ada (anti-dobel 4 menit, peringatan dosen tidak aktif 2 bulan), tetapi belum dipetakan secara eksplisit ke syarat "Otomasi".
13. **Threshold ML & platform dashboard belum final:** Ambang skor kecocokan wajah (`1:1` dan `1:N`), *passive liveness*, serta pilihan platform dashboard (web atau mobile/APK) masih terbuka menunggu pengujian/implementasi.
14. **Status validitas absensi offline:** Belum diputuskan apakah absensi offline langsung dihitung sementara (*provisional*) atau harus menunggu persetujuan admin.

### C. Celah Dokumen, Anggaran & Sinkronisasi Antar File

15. **Tautan produk di `rab_v2.md` belum semuanya final:** Baru AS608 dan paket ESP32-CAM+MB yang memakai tautan produk langsung; OLED, casing, terminal block, baut, dan perlengkapan rakit masih berupa tautan pencarian marketplace.
16. **Tautan Proposal di `rab_v2.md` masih lama:** Baris 12 `rab_v2.md` masih menunjuk ke Google Docs lama, bukan ke `./proposal_v2.md`.
17. **Referensi usang di file pendukung:**
    - `outline.md` baris 3 masih menulis **2 gedung (lobby A & B)** padahal v2 sudah 1 gedung (Lobby Gedung A).
    - `notes/kelompok.md` baris 74 masih menyebut `proposal_v2.md` memakai peran aktor Gedung A & B dan belum selaras dengan bagian 10 `proposal_v2.md`.
    - `notes/TODO.md` bagian A–D masih menyimpan daftar audit lama sebelum Draft 1.3.
    - Repo masih punya dua versi proposal paralel (`drafts/proposal.md` / `final/proposal.md` vs `drafts/proposal_v2.md`) dan belum diputuskan mana yang menjadi dokumen akhir pengumpulan.
