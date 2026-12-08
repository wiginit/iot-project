# Dokumen Spesifikasi Final Project

Mata Kuliah Internet of Things (TR-1533)

Kelompok 3 orang per kelompok

## A. Gambaran Umum

Setiap kelompok membuat satu sistem IoT (Internet of Things) untuk memantau dan mengendalikan sesuatu. Masalahnya dipilih sendiri dari lingkungan sekitar, misalnya rumah, kos, kampus, kebun, atau usaha kecil. Perangkatnya membaca sensor, mengirim data lewat WiFi, lalu data itu bisa dilihat dan perangkatnya bisa diberi perintah dari dashboard.

Final project ini adalah tugas kelompok. Yang dinilai bukan hanya alat yang menyala saat demo. Sistemnya harus berguna sebagai sistem IoT, yaitu menyelesaikan masalah nyata, bisa bertindak sendiri, tetap berjalan otomatis, aman, dan datanya membantu pengguna mengambil keputusan.

## B. Syarat Minimum Sistem

Syarat di bawah berlaku untuk semua kelompok. Kelompok boleh menambah fitur lain, asalkan semua syarat ini terpenuhi lebih dulu.

### Tabel 1 Syarat minimum

| Bagian | Syarat |
| --- | --- |
| Papan | ESP32-S3 DevKit dari lab |
| Sensor | Minimal dua sensor dengan besaran berbeda, misalnya suhu dan cahaya. Boleh memakai sensor dari kit lab, asalkan sesuai dengan masalah yang diangkat |
| Aktuator | Minimal satu aktuator yang bisa dikendalikan dari jarak jauh, misalnya LED, buzzer, servo, kipas DC, pompa mini DC, atau perangkat listrik PLN lewat relay |
| Otomasi | Minimal satu aturan otomatis atau notifikasi yang berjalan tanpa perintah manual, misalnya pompa menyala sendiri saat tanah kering atau peringatan muncul saat suhu melewati batas |
| Komunikasi | Lewat WiFi memakai HTTP (Hypertext Transfer Protocol), MQTT (Message Queuing Telemetry Transport), atau keduanya. Data dikirim dalam format JSON (JavaScript Object Notation) |
| Keamanan | Kalau memakai MQTT, broker wajib memakai TLS (Transport Layer Security) dan login nama pengguna dan sandi. Kalau memakai HTTP, server wajib memakai HTTPS dan token. Sandi dan token tidak ditulis langsung di kode program |
| Server dan dashboard | Broker atau server boleh lokal atau cloud. Dashboard bisa menampilkan data sensor dan mengirim perintah ke aktuator |
| Hemat daya | Ada mode hemat daya, misalnya deep sleep atau interval kirim yang diatur, disertai pengukuran arus dan perkiraan umur baterai |
| Ketahanan | Perangkat tersambung ulang sendiri saat WiFi atau server putus. Kalau sensor gagal dibaca, perangkat mengirim status error dan tidak berhenti bekerja |
| Status perangkat | Dashboard bisa menunjukkan perangkat sedang online atau offline |
| Casing | Perangkat dipasang di dalam casing (enclosure), misalnya kotak plastik, akrilik, atau hasil cetak 3D, sehingga siap dipasang di tempat pemakaian. Rangkaian di dalamnya terpasang kokoh dan tidak lepas saat casing dipindah |

### Yang tidak diperbolehkan

- Memakai broker publik tanpa akun, misalnya test.mosquitto.org atau broker.hivemq.com. Topik di broker seperti ini bisa dibaca siapa saja.
- Mematikan pemeriksaan sertifikat dengan setInsecure() atau curl -k.
- Menulis sandi WiFi, sandi broker, atau token langsung di kode yang diunggah ke GitHub atau dibagikan.
- Memakai layanan cloud berbayar. Paket gratis boleh dipakai.

## C. Batasan Komponen dan Keselamatan

### Komponen dari lab

Komponen berikut sudah tersedia di lab dan tidak perlu dimasukkan ke anggaran.

- ESP32-S3 DevKit beserta kabel USB-C
- Breadboard, kabel jumper, dan resistor
- Sensor DHT11 atau DHT22, LDR (Light Dependent Resistor), dan push button
- LED dan servo SG90

### Komponen baru

- Total harga komponen baru maksimal Rp400.000 per kelompok, sudah termasuk ongkos kirim.
- Anggaran ini juga dipakai untuk casing dan bahan pemasangan, misalnya kotak plastik atau akrilik, PCB (Printed Circuit Board) lubang, terminal block, dan baut.
- Pilih komponen yang mudah dibeli di toko daring dalam negeri dan cantumkan link tokonya. Harga di daftar memakai harga saat daftar dibuat.
- Pengadaan dilakukan lewat program studi. Daftar yang melebihi anggaran atau tidak sesuai aturan keselamatan akan dikembalikan untuk diperbaiki.
- Selama komponen belum datang, kelompok tetap bekerja dengan komponen kit lab sebagai pengganti sementara.

### Keselamatan listrik

- Perangkat listrik PLN 220 V boleh dikendalikan lewat modul relay. Pilih modul relay yang bisa dipicu pin 3,3 V ESP32-S3 dan kemampuan arusnya lebih besar dari kebutuhan perangkat yang dikendalikan.
- Semua sambungan 220 V harus tertutup, misalnya di dalam kotak dengan terminal block, steker, dan stop kontak yang layak. Jalur 220 V tidak boleh lewat breadboard dan tidak boleh ada kabel yang terbuka.
- Rangkaian 220 V wajib diperiksa dosen atau asisten sebelum pertama kali disambungkan ke listrik. Jangan mengubah sambungan selama steker masih tercolok.
- Saat ESP32-S3 menyala ulang atau koneksi putus, relay harus kembali ke keadaan aman, biasanya mati.
- Beban DC (arus searah) yang dikendalikan langsung tanpa relay dibatasi maksimal 12 V.
- Beban yang butuh arus besar, misalnya motor, kipas, atau pompa, tidak boleh disambung langsung ke pin GPIO (General Purpose Input Output). Pakai modul driver atau MOSFET.
- Sumber daya memakai USB 5 V, power bank, adaptor DC, atau baterai. Baterai Li-ion wajib memakai modul pengisi yang punya proteksi.

## D. Luaran

### 1. Proposal

Proposal berisi hal berikut.

1. Masalah yang ingin diselesaikan dan siapa yang akan memakai sistemnya.
2. Kebutuhan sistem, yaitu data apa yang dipantau, apa yang dikendalikan, dan seberapa sering data dikirim.
3. Diagram arsitektur dari perangkat sampai dashboard, termasuk broker atau server yang dipakai.
4. Skema rangkaian dengan nomor pin ESP32-S3 yang dipakai.
5. Rancangan data, yaitu isi pesan JSON, lalu daftar topik MQTT dan endpoint HTTP yang dipakai beserta arah datanya.
6. Rancangan keamanan, yaitu cara login ke broker atau server, cara menyimpan sandi dan token, dan siapa yang boleh mengirim perintah.
7. Daftar komponen final beserta harganya.
8. Pembagian peran dan rencana kerja.

### 2. Sistem utuh

Sistem memenuhi semua syarat di Tabel 1 dan didemokan. Selama komponen proyek belum datang, pengerjaan boleh dimulai dengan komponen kit lab, asalkan isi pesan JSON, topik atau endpoint, dan alur programnya sama dengan rancangan di proposal.

### 3. Kode sumber dan laporan akhir

- Kode sumber firmware dan dashboard dalam satu repository Git, tanpa sandi atau token di dalamnya.
- Laporan akhir yang berisi perubahan dari proposal, hasil pengukuran daya dan perkiraan umur baterai, hasil uji gangguan, dan pembagian kerja tiap anggota.

## E. Pembagian Peran

Tabel berikut hanya contoh pembagian peran. Kelompok boleh membagi tugas dengan cara lain sesuai proyeknya. Pembagian yang dipilih ditulis di formulir usulan dan di proposal.

### Tabel 2 Contoh pembagian peran

| Peran | Tanggung jawab utama |
| --- | --- |
| Perangkat | Rangkaian, sensor, aktuator, sumber daya, dan pengukuran arus |
| Komunikasi dan keamanan | WiFi, HTTP dan MQTT, TLS, login, penyimpanan sandi dan token, serta penanganan saat koneksi putus |
| Server dan dashboard | Broker atau server, cloud, dashboard dua arah, dan penyimpanan data |

## F. Penilaian

Final project dinilai sebagai tugas kelompok. Setiap syarat di Tabel 1 masuk ke salah satu aspek di bawah, jadi kelompok bisa memakai tabel ini untuk mengecek bagian mana yang belum terpenuhi.

### Tabel 3 Aspek penilaian

| Aspek | Yang dinilai |
| --- | --- |
| Proposal | Masalah yang diangkat nyata dan sistem yang dirancang memang menjawab masalah itu. Rancangan arsitektur, data, dan keamanan masuk akal. Daftar komponen sesuai anggaran |
| Hardware | Rangkaian rapi dan sesuai skema. Ada minimal dua sensor dan satu aktuator. Aturan keselamatan dipatuhi, yaitu sambungan 220 V tertutup dan aman, relay kembali mati saat gangguan, dan beban besar memakai driver |
| Casing (Enclosure) | Casing kokoh dan rapi, kabel tidak terjuntai, dan bagian 220 V tertutup rapat. Posisi sensor tetap bisa membaca dengan benar, misalnya sensor suhu tidak terkurung panas dari komponen lain dan sensor cahaya tidak tertutup. Port USB, tombol, dan lampu indikator mudah dijangkau atau terlihat |
| Firmware | Membaca sensor dan mengirim data JSON, menerima perintah, memakai TLS dan login, sandi tidak ada di kode, tersambung ulang sendiri, dan tetap bekerja saat sensor gagal dibaca |
| Software (Dashboard/Client) | Broker atau server sudah aman. Dashboard menampilkan data, bisa mengirim perintah, menunjukkan status online atau offline, dan bisa dipakai orang yang bukan pembuatnya tanpa diajari panjang |
| Integrasi dan Demo | Saat demo, data sensor sampai ke dashboard dan perintah dari dashboard sampai ke aktuator. Sistem tetap berjalan walaupun ditinggal dan pulih sendiri saat WiFi atau server diputus. Kelompok bisa menjelaskan cara kerja sistemnya |
| Laporan dan Dokumentasi | Laporan berisi perubahan dari proposal, hasil pengukuran daya, dan hasil uji gangguan. README dan repository rapi |

Kualitas Sistem IoT dinilai saat demo memakai empat indikator di Tabel 4.

Aspek Kualitas Sistem IoT menilai apakah sistemnya bagus sebagai sistem IoT, bukan sekadar alat yang berjalan. Penilaiannya memakai standar yang sama untuk semua kelompok, jadi setiap kelompok bisa mendapat nilai penuh. Kelompok sebaiknya sudah bisa menjawab semua pertanyaan di Tabel 4 sebelum demo.

### Tabel 4 Indikator kualitas sistem IoT

| Indikator | Pertanyaan pengecek | Tanda kurang |
| --- | --- | --- |
| Otomatis | Apakah sistem bisa bertindak atau memberi peringatan sendiri tanpa ditunggui? | Hanya bisa memantau dan memencet tombol dari jauh |
| Tepat waktu | Apakah data dan perintah sampai cukup cepat untuk kebutuhannya? | Pompa baru menyala lama setelah tombol ditekan |
| Efisien | Apakah daya dan data yang dipakai sebanding dengan kebutuhannya, dan apakah ada mode hemat daya? | Data suhu dikirim tiap detik padahal suhunya berubah pelan |
| Datanya berguna | Apakah data membantu mengambil keputusan, misalnya lewat riwayat, tren, atau ringkasan? | Hanya angka saat ini yang berganti-ganti |

## G. Contoh Ide Proyek

Contoh berikut hanya untuk gambaran. Kelompok dipersilakan memakai ide sendiri.

- Pemantau kelembapan tanah tanaman dengan pompa mini DC yang bisa dinyalakan dari dashboard.
- Pemantau suhu dan kelembapan kamar kos dengan kipas DC yang menyala otomatis atau lewat perintah.
- Pemantau cahaya dan gerak di ruang kelas dengan lampu indikator LED dan pengingat lewat buzzer.
- Pemantau tinggi air di tandon memakai sensor ultrasonik dengan alarm buzzer saat air hampir habis.
