# Submission n8n Study Jam - GDGoC Universitas Widyatama

## 👤 Informasi Peserta
- **Nama Lengkap**: David Karuna Guldi
- **NIM**: 15625002
- **Program Studi**: Teknik Robotika dan Kecerdasan Buatan
- **Username GitHub**: [@hirodav](https://github.com/hirodav)
- **URL Repositori Tugas**: [https://github.com/hirodav/GDGoC-n8n-StudyJam](https://github.com/hirodav/GDGoC-n8n-StudyJam)

---

## 📊 Matriks Progres Tugas (P1 - P5)

| Pertemuan | Topik Tugas | Tautan File Workflow (.json) | Bukti Eksekusi (Screenshot) | Status |
| :---: | :--- | :---: | :---: | :---: |
| **P1** | Pengenalan n8n & Workflow Automation Dasar | [P1_David_Karuna_Guldi.json](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-01/P1_David_Karuna_Guldi.json) | [P1_David_Karuna_Guldi.png](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-01/P1_David_Karuna_Guldi.png) | Selesai |
| **P2** | Webhook Triggers & Data Transformation | [P2_David_Karuna_Guldi.json](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-02/P2_David_Karuna_Guldi.json) | [P2_David_Karuna_Guldi.png](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-02/P2_David_Karuna_Guldi.png) | Selesai |
| **P3** | Advanced API Integration & Error Handling | [P3_David_Karuna_Guldi.json](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-03/P3_David_Karuna_Guldi.json) | [P3_David_Karuna_Guldi.png](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-03/P3_David_Karuna_Guldi.png) | Selesai |
| **P4** | AI Agent & LLM Chain Automation di n8n | [P4_David_Karuna_Guldi.json](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-04/P4_David_Karuna_Guldi.json) | [P4_David_Karuna_Guldi.png](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-04/P4_David_Karuna_Guldi.png) | Selesai |
| **P5** | Capstone Final Project: Smart Autonomous AI | [P5_David_Karuna_Guldi.json](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-05/P5_David_Karuna_Guldi.json) | [P5_David_Karuna_Guldi.png](https://github.com/hirodav/GDGoC-n8n-StudyJam/blob/main/Pertemuan-05/P5_David_Karuna_Guldi.png) | Selesai |

---

## 💡 Ringkasan & Solusi Otomasi (Workflow Highlights)
Tuliskan penjelasan singkat mengenai alur kerja yang telah kamu bangun:
- **Tujuan Workflow**:
  - **P1**: Webhook Aspirasi yang merapikan data pengirim dari Hoppscotch dan membalas otomatis.
  - **P2 (AI Persona Generator)**: Webhook menerima `Nama` dan `Hobi`, lalu Google Gemini membuat komentar singkat 1 paragraf dengan persona yang ramah.
  - **P3 (Smart Review Desk)**: Klasifikasi sentimen review kafe (`POSITIF`, `NETRAL`, `NEGATIF`, `SPAM`) + anti *prompt-injection*, percabangan Switch dengan *fallback*, generator kode voucher `KOPIPUAS-xxx`, dan normalisasi output JSON 6 field.
  - **P4 (Slack AI Bot Temu)**: Asisten AI Slack dua jalur untuk **Kopi Ruang Temu** — memoderasi `#komentar` publik (`POSITIF` + kode voucher `TEMU-xxx`, `NETRAL`, `NEGATIF` + catat tiket ke Google Sheets + mulai DM CS, `SPAM` + hapus pesan via `chat.delete`) serta melayani CS & reservasi lewat DM dengan Google Sheets Tools.
  - **P5 (Lantern Lab AI Store Assistant — Lumi)**: Final Project asisten toko 3D Print **Lantern Lab** (non-Gemini via Groq) dengan dual interface (Hosted Web Chat UI + Slack), klasifikasi 4 intent (`CATALOG`, `CUSTOM_ORDER`, `SUPPORT`, `SPAM`), database Google Sheets 4 tab (`DB_Lantern_Lab`), pencatatan tiket/custom order otomatis, kalkulator harga, dan memori percakapan.
    - *Catatan Slack P5*: Sudah dites live di channel Slack `#all-lantern-lab`. Nama bot sudah diganti di Slack App Settings, tetapi di tampilan Slack belum ikut berubah (masih tampil sebagai `Bot Kopi`).
- **Node Kunci yang Digunakan**: Webhook, Chat Trigger (Hosted Web Chat UI), Edit Fields (Set), Google Gemini, Groq Chat Model (`openai/gpt-oss-20b` & `qwen/qwen3.8-27b`), Slack Trigger, Slack (`Get user`, `Post message`), If (anti-loop), Switch (Rules + Fallback Extra Output), AI Agent, Structured Output Parser, Simple Memory, Calculator Tool, Google Sheets & Google Sheets Tool (`Menu`, `Info_Cafe`, `Pesanan`, `Tiket_CS`, `Reservasi`, serta `DB_Lantern_Lab`: `Katalog`, `Info_Toko`, `Custom_Order`, `Tiket_CS`), HTTP Request (`chat.delete`), Respond to Webhook.
- **Logika Alur Kerja**: Data masuk via Webhook (P1–P3), Slack Trigger (P4), atau Chat Trigger + Slack Trigger dengan filter anti-loop ganda (P5), dinormalisasi lalu diproses AI Agent + Structured Output Parser (Gemini di P2–P4, Groq di P5), diarahkan oleh Switch sesuai kategori/intent (`CATALOG`, `CUSTOM_ORDER` dengan generator kode `LL-xxxx`, `SUPPORT` auto-catat ke Google Sheets `Tiket_CS`, dan `SPAM`), kemudian dijawab melalui channel asal (Web Chat UI, Slack, atau HTTP response).

---

## 🌟 Refleksi & Kesan Belajar
- **P1**: Memahami konsep `Workflow = Trigger + Action` dan webhook sebagai pemicu real-time.
- **P2**: Belajar menghubungkan LLM (Google Gemini), mengatur system message/persona, serta mengaktifkan `Retry On Fail` untuk mengatasi limit sementara.
- **P3**: Mempelajari alur percabangan `Switch` + *fallback*, referensi node eksplisit `$('Format Input')` setelah node AI menimpa `$json`, dan normalisasi skema JSON akhir agar bisa disatukan ke satu `Respond to Webhook`.
- **P4**: Membangun multi-agent workflow terhubung ke Slack & Google Sheets, mempelajari proteksi anti-loop pesan bot, serta men-debug integrasi Slack Events API (memastikan *Socket Mode* OFF dan *Signing Secret* cocok agar webhook n8n menerima event dengan aman).
- **P5**: Merancang Final Project end-to-end berarsitektur dual-interface (`Web Chat UI` & `Slack`) menggunakan provider AI non-Gemini (**Groq**), mengoptimalkan limit token per menit dengan membagi classifier (`openai/gpt-oss-20b`) dan agent utama (`qwen/qwen3.8-27b`), serta mengintegrasikan operasi baca/tulis Google Sheets secara real-time siap demo di Playtest Day.
