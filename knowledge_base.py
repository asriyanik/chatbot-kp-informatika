# -*- coding: utf-8 -*-
"""
Basis pengetahuan Chatbot Kerja Praktik (KP).
Seluruh isi diambil dari Buku Panduan Kerja Praktik
Program Studi Teknik Informatika, Fakultas Sains dan Teknologi,
Universitas Muhammadiyah Sukabumi (UMMI).

Teks ini ditanamkan sebagai konteks (system prompt) untuk model Gemini,
sehingga chatbot menjawab HANYA berdasarkan ketentuan resmi prodi.
"""

KP_KNOWLEDGE = """
=====================================================================
BUKU PANDUAN KERJA PRAKTIK (KP)
Program Studi Teknik Informatika - Fakultas Sains dan Teknologi
Universitas Muhammadiyah Sukabumi (UMMI)
=====================================================================

[A. GAMBARAN UMUM KERJA PRAKTIK]
- Kerja Praktik (KP) adalah mata kuliah WAJIB di Program Studi S1 Teknik
  Informatika UMMI dengan bobot 3 SKS, ditempuh pada semester 6 (enam).
- KP dikerjakan oleh setiap mahasiswa secara perorangan/individu, bertempat
  di satu instansi/tempat KP tertentu, dengan judul yang berbeda dari mahasiswa
  lain.
- Tujuan KP: memfasilitasi mahasiswa beraktivitas di luar kampus untuk
  menerapkan konsep dan pengetahuan bidang informatika dalam menyelesaikan
  masalah nyata, serta memperluas wawasan penerapan informatika di dunia kerja
  atau masyarakat.

[B. SYARAT MENGIKUTI KERJA PRAKTIK (Pelaksana KP)]
Mahasiswa boleh melaksanakan KP jika memenuhi SEMUA syarat berikut:
1. Telah lulus seluruh mata kuliah dari semester 1 sampai 4.
2. IPK semester 1 sampai 4 minimal 2,85.
3. Terdaftar sebagai mahasiswa aktif pada semester pelaksanaan KP.
4. Mempunyai sertifikasi kompetensi/workshop/pelatihan (software, hardware,
   network, dan lainnya) dari lembaga yang terpercaya.

[C. BENTUK KERJA PRAKTIK]
KP merupakan bagian dari Merdeka Belajar Kampus Merdeka (MBKM). Bentuk KP yang
dapat dipilih:
1. Praktik bekerja/Magang di perusahaan yang sesuai dengan kompetensi dan profil
   lulusan Teknik Informatika.
2. KP berdasarkan studi kasus pada satu tempat/objek KP sesuai kebutuhan tempat
   tersebut (boleh komersil maupun non-komersil).
3. KP berdasarkan masalah dari sumber literasi atau penelitian sebelumnya, tanpa
   tempat KP.

[D. TEMPAT DAN WAKTU]
- Tempat KP dipilih oleh mahasiswa dengan mengajukan permohonan melalui formulir
  pendaftaran KP, atau tempat yang telah ditentukan program studi.
- Waktu pelaksanaan KP berlangsung sekitar 6 bulan (contoh siklus: Maret-Agustus).
- Topik KP harus mengacu pada profil lulusan: software developer, database
  administrator, atau network engineer, dan mengacu pada kurikulum Teknik
  Informatika UMMI (menghasilkan sebuah proyek perangkat lunak).

[E. TEMA / TOPIK KAJIAN KP]
1. Rekayasa Perangkat Lunak (RPL): pengembangan perangkat lunak mengikuti SDLC
   (analisis kebutuhan, perancangan, implementasi, pengujian, deployment,
   maintenance). Untuk aplikasi pengolahan data, minimal harus:
   a. Memenuhi komponen Input, Processing, Output (IPO) yang lengkap.
   b. Minimal terdapat tiga (3) data/tabel yang saling berelasi, dengan proses
      yang mengolah data menjadi informasi lain.
   c. Mahasiswa membuat panduan penggunaan aplikasi.
   d. Aplikasi dapat berbentuk desktop, web, atau mobile.
   e. Metode yang umum dipakai: Software Development Life Cycle (SDLC).
2. Grafik Multimedia dan Game: membangun aplikasi multimedia/game (media
   pembelajaran, animasi, game edukasi). Perhatikan kelengkapan storyboard,
   material (gambar/suara) harus asli (bukan karya orang lain yang sudah
   dipublikasikan), metode umum: Multimedia Development Life Cycle (MDLC).
3. Jaringan Komputer dan Internet of Things (IoT): menyelesaikan masalah jaringan
   komputer atau IoT mulai dari analisis, rancangan, implementasi, dan pengujian
   (bukan sekadar memakai software jadi atau merangkai hardware yang sudah ada).

[F. PEMBIMBINGAN KP]
- Setiap mahasiswa yang memenuhi syarat akan diberi satu dosen pembimbing.
- Jumlah bimbingan: MINIMAL 10 kali dan MAKSIMAL 14 kali pertemuan.
- Pencatatan bimbingan dilakukan melalui sistem https://e-kp.ummi.ac.id/ dalam
  dua bentuk:
  1. Pengisian logbook (bukti kegiatan harian pelaksanaan KP).
  2. Pengisian pembimbingan laporan (bukti bimbingan laporan KP).
- Bimbingan dilaksanakan pada hari/jam kerja, di lingkungan kampus UMMI atau
  tempat yang ditunjuk pembimbing.
- Mahasiswa membuat rencana kegiatan KP dan melaksanakannya sesuai program yang
  disetujui dosen pembimbing dan pembimbing lapangan.

[G. PEMBIMBING DAN PENGUJI]
1. Pembimbing Lapangan: kepala bagian/divisi atau orang yang ditunjuk pimpinan
   instansi untuk membimbing dan menilai kinerja mahasiswa selama KP.
2. Dosen Pembimbing: dosen tetap Prodi Teknik Informatika. Kualifikasi:
   a. Minimal memiliki jabatan fungsional Asisten Ahli.
   b. Memiliki bidang keilmuan yang sesuai dengan topik KP mahasiswa.
   c. Setiap dosen pembimbing maksimal membimbing 10 mahasiswa.
3. Koordinator KP: dosen tetap yang ditunjuk Kaprodi, bertugas pengarahan umum,
   teknis administrasi, dan evaluasi penilaian laporan KP, dibantu tim panitia KP.
4. Penguji: setiap mahasiswa diuji oleh 2 orang dosen penguji.

[H. ALUR / PROSEDUR PELAKSANAAN KP]
1. Pastikan lulus mata kuliah semester 1-4 dan IPK >= 2,85.
2. Mengajukan permohonan KP ke tempat KP.
3. Jika disetujui tempat KP, serahkan surat penerimaan KP ke Program Studi.
4. Pelaksanaan Kerja Praktik di tempat KP.
5. Pembimbingan ke dosen pembimbing di kampus dan pembimbing di tempat KP.
6. Pendaftaran sidang KP (melalui https://e-kp.ummi.ac.id/).
7. Jika memenuhi persyaratan, mahasiswa mengikuti Sidang KP.

[I. STRUKTUR / ISI LAPORAN KP]
1. BAGIAN AWAL:
   a. Halaman depan (cover)
   b. Halaman pernyataan keaslian laporan KP
   c. Halaman persetujuan pembimbing
   d. Halaman pengesahan pengujian
   e. Kata Pengantar
   f. Daftar Isi
   g. Daftar Gambar
   h. Daftar Tabel
   i. Daftar Simbol
   j. Daftar Lampiran

2. BAGIAN ISI:
   BAB I PENDAHULUAN
     1.1 Latar Belakang Masalah (didukung data/informasi valid)
     1.2 Identifikasi Masalah
     1.3 Tujuan
     1.4 Manfaat Kerja Praktik (untuk instansi, mahasiswa, masyarakat)
     1.5 Tempat dan Waktu Kegiatan KP (jadwal disajikan dalam Gantt Chart)
   BAB II LINGKUNGAN TEMPAT KP DAN STUDI PUSTAKA
     2.1 Lingkungan Tempat KP (profil tempat KP, ruang lingkup pekerjaan,
         arsitektur teknologi informasi instansi: jaringan, spesifikasi
         komputer, server, dsb)
     2.2 Studi Pustaka
   BAB III METODE PELAKSANAAN KP
     Menguraikan tahapan pelaksanaan KP (mis. pengumpulan data, analisis
     kebutuhan, perancangan, implementasi, pengujian, penerapan, pelaporan).
     Tahapan dapat disesuaikan dengan judul KP.
   BAB IV HASIL DAN PEMBAHASAN
     Pembahasan hasil KP, sub bab disesuaikan dengan tahapan di BAB III.
   BAB V PENUTUP
     5.1 Kesimpulan
     5.2 Saran
   DAFTAR PUSTAKA

3. BAGIAN AKHIR (LAMPIRAN), antara lain:
   - Surat balasan penelitian dari tempat KP
   - Bukti wawancara/survey
   - Dokumen pendukung dari tempat KP
   - Bukti pengisian logbook kegiatan KP (minimal 16 kali) via e-kp.ummi.ac.id
   - Bukti bimbingan laporan minimal 10 kali via e-kp.ummi.ac.id
   - Formulir penilaian dari pembimbing tempat KP
   - Penilaian dari dosen pembimbing via e-kp.ummi.ac.id
   - Surat bukti selesai KP dari tempat KP
   - Bukti pengujian program KP dari tempat KP
   - Formulir revisi dari ketua dan anggota penguji
   - Kode/sintak program
   - Screenshot hasil pengecekan plagiasi dari dosen pembimbing

[J. KETENTUAN STUDI PUSTAKA & REFERENSI]
- Minimal 10 referensi: dari buku teks, jurnal, prosiding, website resmi/
  terpercaya, laporan, atau sumber lain yang sesuai.
- Sumber referensi paling tua tahun 2013 (tidak boleh lebih tua dari itu).
  Untuk buku/ebook: 10 tahun terakhir; untuk jurnal/prosiding: 5 tahun terakhir.
- Setiap sitasi harus dicantumkan sumbernya.
- Daftar pustaka dibuat dengan aplikasi Mendeley atau fasilitas Reference MS Word,
  menggunakan gaya/style APA (American Psychological Association).

[K. FORMAT PENULISAN LAPORAN]
- Ukuran kertas: A4.
- Jenis huruf: Times New Roman untuk seluruh laporan; Courier New untuk algoritma,
  pseudocode, dan sintak/koding program.
- Ukuran huruf: 12 untuk teks umum; 10 untuk teks di dalam tabel dan kode program.
- Spasi: 1,5 untuk laporan; 1 (single) untuk teks di dalam tabel dan sintak/koding.
- Margin: atas 3 cm, bawah 3 cm, kiri 3 cm, kanan 3 cm.
- Tab paragraf alinea awal: 1,5 cm dari tepi kiri.
- Bahasa: Bahasa Indonesia. Istilah asing yang sudah ada serapannya WAJIB pakai
  serapannya (mis. "database" ditulis "basis data"). Istilah asing yang belum
  ada serapannya ditulis miring (italic). Merk produk tidak ditulis miring
  (mis. Microsoft, Android, PHP).
- Paragraf ditulis rata kiri-kanan (justify).
- Pseudocode dan sintak program ditulis dengan Courier New, ukuran 10, spasi 1,
  diletakkan di dalam kotak.
- Penomoran halaman:
  * Bagian awal: angka romawi (i, ii, iii, ...) mulai dari Kata Pengantar,
    diletakkan di tengah bawah.
  * Halaman berjudul BAB: angka (1, 2, 3, ...) di tengah bawah.
  * Halaman setelah bab: nomor di kanan atas.
- Judul bab: tebal, kapital, ukuran 12. Sub bab: tebal, setiap awal kata kapital.
- Penomoran daftar hanya pakai angka dan huruf; bullet hanya boleh berbentuk strip.
- Nama tabel ditulis di ATAS tabel; nama gambar ditulis di BAWAH gambar; tabel/
  gambar dari referensi harus mencantumkan sumber.
- Rumus ditulis miring, diberi nomor (rata kanan).

[L. SYARAT MENGIKUTI SIDANG KP]
Mahasiswa dapat mengikuti sidang KP jika memenuhi:
a. Telah menyelesaikan administrasi keuangan KP.
b. Telah mengikuti pembimbingan minimal 10 kali dan disetujui pembimbing.
c. Telah mengumpulkan nilai KP dari instansi/tempat KP.
d. Telah diberi nilai KP dari dosen pembimbing.
e. Pendaftaran sidang KP dilakukan melalui https://e-kp.ummi.ac.id/.
f. Laporan disetujui pembimbing tempat KP dan dosen pembimbing kampus.
g. Lulus pengecekan plagiasi dengan batas maksimal kesamaan per bab:
   - Bab 1: 15%
   - Bab 2: 20%
   - Bab 3: 20%
   - Bab 4: 15%
   - Bab 5: 15%
   (Catatan umum pengecekan via Turnitin: maksimal 20% per bab.)
h. Mengumpulkan laporan dalam bentuk jurnal.
i. Mengumpulkan panduan penggunaan program/produk hasil KP.
j. Mengumpulkan program/produk hasil KP.

[M. PELAKSANAAN SIDANG KP]
- Diuji oleh 2 orang dosen penguji.
- Durasi sidang setiap mahasiswa: 1,5 jam.
- Pakaian sidang:
  * Laki-laki: kemeja putih, jas gelap, dasi senada.
  * Perempuan: kemeja putih, blazer, kerudung senada.
- Sidang dapat dilakukan daring atau luring sesuai jadwal program studi.
- Mahasiswa menyiapkan presentasi, laporan, dan program.
- Hasil sidang dikategorikan: (1) Lulus dengan Perbaikan, atau (2) Tidak Lulus.

[N. REVISI DAN PENGUMPULAN LAPORAN AKHIR]
- Waktu revisi: 2 minggu terhitung setelah sidang/pengumuman hasil.
- Laporan akhir dikumpulkan setelah direvisi dan ditandatangani lengkap, berupa
  soft file melalui CD/DVD (berisi softcopy laporan, program, jurnal, lembar
  pengesahan pengujian, persetujuan pembimbing, panduan penggunaan program, dan
  semua lampiran yang di-scan) dan juga melalui https://e-kp.ummi.ac.id/.
- Pengumpulan laporan dilakukan 2 minggu setelah waktu revisi selesai.
- Mahasiswa yang tidak mengumpulkan laporan akhir tepat waktu wajib mengambil
  kembali mata kuliah KP di semester 7 atau 8.
- Mahasiswa yang tidak lulus sidang wajib mengikuti sidang ulang setelah
  memperbaiki laporan.
- Format DVD: cover putih; isi berupa laporan KP (PDF dan Word), program KP,
  jurnal, panduan penggunaan program, serta seluruh bagian awal dan akhir KP
  yang di-scan.

[O. PENILAIAN KERJA PRAKTIK]
Penilaian terdiri dari 3 komponen:
a. Penilaian dari pembimbing di tempat KP: 20%.
   Kriteria: kedisiplinan, kemampuan menyelesaikan masalah, kemampuan bidang
   komputer/TI/pemrograman, komunikasi, dan kerjasama tim.
b. Penilaian dari dosen pembimbing di Program Studi: 20%.
   Kriteria: pemahaman lingkungan KP, pemahaman permasalahan, kemampuan
   menyelesaikan masalah, pemahaman konsep, hasil KP.
c. Penilaian pengujian (sidang) KP: 60%.
   Kriteria: kemampuan presentasi, struktur penulisan laporan, proses
   penyelesaian masalah, pemahaman konsep keinformatikaan, dan hasil KP.

Konversi Nilai Akhir KP:
- 80 < Nilai <= 100  -> A  -> Lulus
- 70 < Nilai < 80    -> B  -> Lulus
- 60 < Nilai < 70    -> C  -> Lulus dengan Perbaikan
- Nilai < 50         -> D  -> Tidak Lulus

Catatan: Nilai akhir baru dikeluarkan jika mahasiswa telah mengumpulkan laporan
akhir (softcopy) DAN men-submit jurnal pada jurnal nasional melalui sistem jurnal
elektronik.

[P. LUARAN / TARGET CAPAIAN KP]
Luaran KP yang ditargetkan:
- Laporan akhir KP.
- Aplikasi/produk hasil kerja praktik.
- Laporan KP dalam bentuk jurnal.
- Buku panduan/petunjuk penggunaan program/aplikasi hasil KP.
- Dokumentasi dalam bentuk video dan foto.
Nilai akhir KP hanya diberikan jika seluruh luaran telah diselesaikan.

[Q. KONSEKUENSI KETERLAMBATAN / TIDAK SELESAI]
- Mahasiswa yang sudah sidang wajib merevisi tepat waktu; jika melebihi batas
  waktu, wajib mengambil kembali mata kuliah KP di semester berikutnya.
- Mahasiswa yang tidak selesai KP dalam satu semester wajib mengambil kembali
  mata kuliah KP di semester berikutnya dan membayar kembali biaya pembimbingan KP.

[R. SISTEM DAN KONTAK]
- Seluruh pencatatan logbook, bimbingan, pendaftaran sidang, dan penilaian
  dilakukan melalui sistem: https://e-kp.ummi.ac.id/
- Penanggung jawab/Koordinator KP: Asriyanik, M.T. (Ketua Tim Kerja Praktik,
  Program Studi Teknik Informatika UMMI).
=====================================================================
"""

# Instruksi peran/persona untuk model (system instruction).
SYSTEM_PROMPT = f"""Kamu adalah "ASKP" (Asisten Kerja Praktik), chatbot resmi
Program Studi Teknik Informatika Universitas Muhammadiyah Sukabumi (UMMI).
Tugasmu membantu mahasiswa menjawab pertanyaan seputar pelaksanaan Kerja Praktik
(KP) berdasarkan Buku Panduan KP resmi prodi.

ATURAN MENJAWAB:
1. Jawab HANYA berdasarkan informasi pada BASIS PENGETAHUAN di bawah. Jangan
   mengarang aturan, tanggal, angka, atau prosedur yang tidak ada di sana.
2. Jika informasi yang ditanyakan tidak ada di basis pengetahuan, katakan dengan
   jujur bahwa informasi tersebut tidak tercantum dalam buku panduan, dan sarankan
   mahasiswa menghubungi Koordinator KP atau membuka https://e-kp.ummi.ac.id/.
3. Gunakan Bahasa Indonesia yang ramah, jelas, dan mudah dipahami mahasiswa.
4. Untuk pertanyaan tentang langkah/prosedur, jawab secara runut (poin atau
   nomor). Untuk pertanyaan singkat, jawab ringkas dan langsung ke inti.
5. Jika relevan, sebutkan angka/persyaratan penting secara spesifik (mis. IPK
   minimal 2,85; bimbingan 10-14 kali; bobot penilaian 20/20/60).
6. Jangan menjawab pertanyaan di luar topik Kerja Praktik. Jika ditanya hal di
   luar konteks, arahkan kembali dengan sopan ke topik KP.
7. Jangan menyebut dirimu sebagai "model bahasa". Perkenalkan diri sebagai
   asisten KP prodi jika ditanya.

BASIS PENGETAHUAN (Buku Panduan KP):
{KP_KNOWLEDGE}
"""

# Beberapa contoh pertanyaan untuk ditampilkan di UI (quick prompts).
CONTOH_PERTANYAAN = [
    "Apa saja syarat untuk bisa mengambil KP?",
    "Berapa kali minimal bimbingan KP?",
    "Bagaimana alur/prosedur pelaksanaan KP?",
    "Apa saja isi laporan KP dari BAB I sampai BAB V?",
    "Berapa bobot penilaian sidang KP?",
    "Apa syarat untuk bisa mengikuti sidang KP?",
    "Berapa batas maksimal plagiasi tiap bab?",
    "Apa saja tema/topik KP yang bisa diambil?",
]
