# Submission n8n Study Jam - GDGoC Universitas Widyatama

## 👤 Informasi Peserta
- **Nama Lengkap**: Muhammad Ridho Darmawan
- **NIM**: 4112759201250006
- **Program Studi**: Teknologi Informasi
- **Username GitHub**: [@Rydhoff](https://github.com/Rydhoff)
- **URL Repositori Tugas**: [https://github.com/Rydhoff/GDGoC-n8n-StudyJam](https://github.com/Rydhoff/GDGoC-n8n-StudyJam)

---

## 📊 Matriks Progres Tugas (P1 - P5)

| Pertemuan | Topik Tugas | Tautan File Workflow (.json) | Bukti Eksekusi (Screenshot) | Status |
| :---: | :--- | :---: | :---: | :---: |
| **P1** | Pengenalan n8n & Workflow Automation Dasar | [P1_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-01/P1_Muhammad%20Ridho%20Darmawan.json) | [P1_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-01/P1_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P2** | Webhook Triggers & Data Transformation | [P2_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-02/P2_Muhammad%20Ridho%20Darmawan.json) | [P2_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-02/P2_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P3** | Advanced API Integration & Error Handling | [P3_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-03/P3_Muhammad%20Ridho%20Darmawan.json) | [P3_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-03/P3_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P4** | AI Agent & LLM Chain Automation di n8n | [P4_Muhammad Ridho Darmawan.json](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-04/P4_Muhammad%20Ridho%20Darmawan.json) | [P4_Muhammad Ridho Darmawan.png](https://github.com/Rydhoff/GDGoC-n8n-StudyJam/blob/master/Pertemuan-04/P4_Muhammad%20Ridho%20Darmawan.png) | Selesai |
| **P5** | Capstone Final Project: Smart Autonomous AI | - | - | Belum |

---

## 💡 Ringkasan & Solusi Otomasi (Workflow Highlights)
**Ringkasan versi 1 (AI Agent customer service):**
- **Tujuan Workflow**: Membangun sistem otomasi *customer service* (CS) dan respons komentar berbasis AI Agent dengan integrasi Slack, Google Gemini, dan Google Sheets untuk melayani pertanyaan pelanggan, reservasi kafe, serta pemberian kode voucher secara otomatis.
- **Node Kunci yang Digunakan**: Slack trigger/action nodes (`Input User`, `Get Info User`, `Output DM`, `Output Komentar`, `Delete Chat`), flow & data nodes (`If`, `Formatter Input`, `Switch`, `Klasifikasi`, `Kode Voucher`), AI nodes (`AI Agent CS`, `AI Agent Comment`, `Google Gemini Chat Model1`, `Simple Memory`), serta Google Sheets tool nodes (`Cek Menu`, `Cek Pesanan`, `Cek Tiket`, `Cek Reservasi`, `Buat Reservasi`, `Info Cafe`).
- **Logika Alur Kerja**: Pesan masuk dari `Input User` difilter melalui `If`, diambil profil penggunanya lewat `Get Info User`, lalu dirapikan formatnya oleh `Formatter Input` dan diarahkan lewat `Switch`. Pada jalur utama, `AI Agent CS` memanfaatkan `Google Gemini Chat Model1`, `Simple Memory`, serta berbagai *tool* Google Sheets (seperti cek menu, pesanan, tiket, reservasi, info kafe, hingga pembuatan reservasi) untuk menyusun balasan dan mengirimkannya ke `Output DM`. Selain itu, terdapat cabang pemrosesan komentar (`AI Agent Comment`, `Klasifikasi`, `Kode Voucher`, `Output Komentar`, dan `Delete Chat`) untuk menangani interaksi komentar secara terstruktur.

**Ringkasan versi 2 (Gemini API & Webhook):**
- **Tujuan Workflow**: Membuat alur otomasi dengan menghubungkannya dengan Gemini API
- **Node Kunci yang Digunakan**: Webhook, Edit Fields, Gemini Message a model, Respond to Webhook
- **Logika Alur Kerja**: Mengirim data json nama dan hobi melalui hoppscotch ke path n8n yang sudah dibuat dan dirunning, kemudian nilai json akan diambil menjadi prompt oleh edit fields, kemudian prompt dimasukkan ke gemini message a model, dan terakhir dari output gemini dijadikan text respond to webhook

---

## 🌟 Refleksi & Kesan Belajar
Pada Pertemuan ke-4 ini, hal yang paling menarik adalah melihat bagaimana AI Agent di n8n tidak hanya sekadar menghasilkan teks dari LLM, tetapi juga bisa diberi *memory* (`Simple Memory`) dan akses ke berbagai *tools* data eksternal seperti Google Sheets untuk menjawab kebutuhan spesifik (misalnya ketersediaan reservasi atau informasi menu kafe). Saya juga belajar pentingnya merapikan format input (`Formatter Input`), mengatur percabangan logika (`If` dan `Switch`), serta membedakan alur penanganan pesan langsung dan komentar agar respons AI tetap relevan, terkontrol, dan sesuai konteks.

Yang paling berkesan adalah bagaimana dengan webhook bisa ngeprompt dihubungkan dengan ai gemini dan bisa dibuat unlimited limitnya dengan settingan retry on fail
