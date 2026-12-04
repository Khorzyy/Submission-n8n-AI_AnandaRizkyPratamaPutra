# Submission n8n Study Jam - GDGoC Universitas Widyatama

## 👤 Informasi Peserta
- **Nama Lengkap**: Muhammad Ridho Darmawan
- **NIM**: 4112759201250006
- **Program Studi**: Teknologi Informasi
- **Username GitHub**: [@rydhoff](https://github.com/Rydhoff)
- **URL Repositori Tugas**: https://github.com/Rydhoff/GDGoC-n8n-StudyJam

---

## 📊 Matriks Progres Tugas (P1 - P5)

| Pertemuan | Topik Tugas | Tautan File Workflow (.json) | Bukti Eksekusi (Screenshot) | Status |
| :---: | :--- | :---: | :---: | :---: |
| **P1** | Pengenalan n8n & Workflow Automation Dasar | [P1_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-01/P1_Muhammad%20Ridho%20Darmawan.json) | [P1_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-01/P1_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P2** | Webhook Triggers & Data Transformation | [P2_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-02/P2_Muhammad%20Ridho%20Darmawan.json) | [P2_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-02/P2_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P3** | Advanced API Integration & Error Handling | [P3_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-03/P3_Muhammad%20Ridho%20Darmawan.json) | [P3_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-03/P3_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P4** | AI Agent & LLM Chain Automation di n8n | [P4_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-04/P4_Muhammad%20Ridho%20Darmawan.json) | [P4_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-04/P4_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P5** | Capstone Final Project: Smart Autonomous AI | [P5_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-05/P5_Muhammad%20Ridho%20Darmawan.json) | [P5_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-05/P5_Muhammad%20Ridho%20Darmawan.png) | Selesai |

---

## 💡 Ringkasan & Solusi Otomasi (Workflow Highlights)
Tuliskan penjelasan singkat mengenai alur kerja yang telah kamu bangun:
- **Tujuan Workflow**: Membangun sistem otomasi *customer service* (CS), penjadwalan/reservasi layanan bengkel, serta pencatatan keluhan pelanggan berbasis AI Agent dengan integrasi Telegram, OpenRouter (`Baidu: ERNIE-5.5-Flash-Preview`), dan Google Sheets untuk melayani informasi layanan, estimasi harga, pengecekan serta pembaruan slot jadwal, pencatatan booking dan keluhan, serta pencatatan log aktivitas secara terstruktur.
- **Node Kunci yang Digunakan**: Trigger & aksi Telegram (`Telegram Trigger`, `Send Telegram Reply`), kontrol alur & memori (`If`, `AI Agent`, `OpenRouter Chat Model`, `Simple Memory`), serta node/tool Google Sheets (`Services`, `FAQ`, `Schedule`, `Update Schedule Slot`, `Bookings`, `Complaints Tool`, `Activity_Logs`).
- **Logika Alur Kerja**: Pesan yang masuk melalui `Telegram Trigger` difilter terlebih dahulu lewat node `If` untuk mencegah loop atau pesan yang tidak relevan, kemudian diproses oleh `AI Agent` yang didukung `OpenRouter Chat Model` (`Baidu: ERNIE-5.5-Flash-Preview`) dan `Simple Memory`. Berdasarkan konteks percakapan, `AI Agent` memanggil *tool* Google Sheets yang sesuai—seperti membaca informasi layanan/FAQ, memeriksa dan memperbarui slot serta `booked_count` pada `Schedule`, mencatat reservasi baru ke `Bookings`, maupun mencatat keluhan pelanggan ke `Complaints`—sebelum mengirimkan balasan ke pengguna lewat `Send Telegram Reply` dan merekam riwayat interaksi ke `Activity_Logs`.

---

## 🌟 Refleksi & Kesan Belajar
Pada pengembangan **NEXRION** untuk **Rx Automotive Center**, hal yang paling terasa adalah bagaimana AI Agent di n8n dapat dikombinasikan dengan memori percakapan (`Simple Memory`) dan *tool* Google Sheets agar tidak hanya menjawab pertanyaan umum, tetapi juga menjaga sinkronisasi data operasional seperti slot jadwal (`Schedule`), pemesanan (`Bookings`), dan keluhan (`Complaints`). Saya juga belajar pentingnya menjaga konsistensi skema database, merapikan format parameter serta aturan *system prompt* agar panggilan *tool* tetap andal, dan melakukan pengujian *end-to-end* serta penyesuaian tampilan bot sebelum pengumpulan akhir.
