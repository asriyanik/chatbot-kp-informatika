# 🎓 ASKP - Asisten Kerja Praktik (Chatbot)

Chatbot berbasis AI untuk membantu mahasiswa **Program Studi Teknik Informatika, Universitas Muhammadiyah Sukabumi (UMMI)** menjawab pertanyaan seputar pelaksanaan **Kerja Praktik (KP)**: syarat, alur pendaftaran, bimbingan, struktur laporan, sidang, penilaian, dan lainnya.

Dibuat sebagai **Final Project** pelatihan *LLM-Based Tools and Gemini API Integration for Data Scientists* (Hacktiv8 - Maju Bareng AI).

---

## ✨ Fitur

- 💬 Antarmuka chat interaktif berbasis **Streamlit**.
- 🧠 Ditenagai **Google Gemini API** (`gemini-2.5-flash`).
- 📘 Menjawab berdasarkan **Buku Panduan KP resmi** prodi (knowledge base ditanam di system prompt), sehingga minim halusinasi.
- 🔁 **Memory percakapan**: bot mengingat konteks tanya-jawab sebelumnya.
- ⚙️ **Konfigurasi parameter** Gemini (`temperature`, `top_p`, `max_output_tokens`) untuk jawaban yang konsisten.
- 💡 **Contoh pertanyaan** sekali klik di sidebar.
- 🔐 API key aman lewat **Streamlit Secrets** (tidak ikut ter-commit ke GitHub).

---

## 🧩 Arsitektur Singkat

```
Pengguna (mahasiswa)
        │  pertanyaan
        ▼
   Streamlit (UI chat)  ──►  Gemini API (gemini-2.5-flash)
        ▲                         │
        │   jawaban               │  system_instruction =
        └─────────────────────────┘  System Prompt + Buku Panduan KP
```

Pendekatan yang dipakai: **prompt sederhana** (seluruh ketentuan KP dimasukkan ke `system_instruction`), bukan RAG. Cocok karena dokumen panduan berukuran ringkas dan stabil.

---

## 📁 Struktur Proyek

```
chatbot-kp-informatika/
├── app.py                 # Aplikasi utama Streamlit
├── knowledge_base.py      # Ketentuan KP + system prompt + contoh pertanyaan
├── requirements.txt       # Dependensi
├── README.md              # Dokumentasi ini
├── .gitignore             # Mengabaikan secrets & cache
└── .streamlit/
    ├── config.toml            # Tema tampilan
    └── secrets.toml.example   # Contoh format API key
```

---

## 🔑 1. Mendapatkan Gemini API Key

1. Buka **Google AI Studio**: https://aistudio.google.com/app/apikey
2. Klik **Create API Key**, lalu salin key-nya.
3. Simpan baik-baik (jangan dibagikan ke publik).

---

## 💻 2. Menjalankan Secara Lokal

```bash
# 1. Clone repositori
git clone https://github.com/asriyanik/chatbot-kp-informatika.git
cd chatbot-kp-informatika

# 2. (Opsional) buat virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependensi
pip install -r requirements.txt

# 4. Siapkan API key
#    Salin .streamlit/secrets.toml.example menjadi .streamlit/secrets.toml,
#    lalu isi GEMINI_API_KEY dengan key Anda.

# 5. Jalankan
streamlit run app.py
```

Aplikasi terbuka otomatis di `http://localhost:8501`.
Jika tidak memakai `secrets.toml`, API key bisa langsung diketik pada kolom di sidebar.

---

## ☁️ 3. Deploy ke Streamlit Community Cloud (gratis)

1. **Push proyek ini ke GitHub** (lihat bagian 4 di bawah).
2. Buka https://share.streamlit.io/ dan login dengan akun GitHub.
3. Klik **Create app** → pilih repositori, branch `main`, dan main file `app.py`.
4. Klik **Advanced settings** → **Secrets**, lalu isi:
   ```toml
   GEMINI_API_KEY = "api-key-gemini-anda"
   ```
5. Klik **Deploy**. Tunggu beberapa menit hingga aplikasi online.
6. Anda akan mendapat URL publik, mis. `https://askp-kp-informatika.streamlit.app`.

---

## 🐙 4. Mengunggah ke GitHub

```bash
cd chatbot-kp-informatika
git init
git add .
git commit -m "Final Project: Chatbot Kerja Praktik Teknik Informatika UMMI"
git branch -M main
git remote add origin https://github.com/asriyanik/chatbot-kp-informatika.git
git push -u origin main
```

> Pastikan `.streamlit/secrets.toml` **tidak** ikut ter-push (sudah diatur di `.gitignore`).

---

## 📸 5. Mengambil Screenshot UI (untuk deliverable)

Jalankan aplikasi, lalu ambil tangkapan layar pada momen:
1. Tampilan awal (sapaan + sidebar contoh pertanyaan).
2. Satu sesi tanya-jawab, mis. "Apa saja syarat untuk bisa mengambil KP?".
3. Jawaban prosedur, mis. "Bagaimana alur pelaksanaan KP?".

---

## ✅ Pemenuhan Deliverable Final Project

| Deliverable | Status |
|---|---|
| Use case + konfigurasi parameter | ✔️ Education/Info bot KP, `temperature=0.3`, `top_p=0.95`, `max_output_tokens=1024` |
| Model AI memproses bahasa alami | ✔️ Google Gemini (`gemini-2.5-flash`) |
| URL repositori GitHub | ✔️ (isi setelah di-push) |
| Screenshot User Interface | ✔️ (lihat bagian 5) |
| Fitur tambahan | ✔️ Memory percakapan, domain pengetahuan khusus (KP), quick prompts |

---

## 📚 Keterkaitan dengan Materi Pelatihan

- **Sesi 1** — Konfigurasi Gemini (temperature, top_p, max output tokens) & teknik prompting (role-based + instructional prompting pada system prompt).
- **Sesi 3** — Streamlit untuk UI chatbot (`st.chat_message`, `st.chat_input`) & deploy ke Streamlit Cloud.

---

## 👩‍🏫 Penanggung Jawab KP

Koordinator Kerja Praktik — Program Studi Teknik Informatika UMMI.
Sistem KP: https://e-kp.ummi.ac.id/

> Catatan: Chatbot ini bersifat membantu. Untuk keputusan resmi, mahasiswa tetap mengacu pada buku panduan dan arahan Koordinator KP.
