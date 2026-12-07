# 🧸 FocusPet Cozy — Timer Fokus & Perencana Belajar Siswa

## 1. Rumusan Masalah
Aplikasi ini dibuat untuk **pelajar/siswa SMA** yang mengalami masalah **sulit menjaga fokus belajar dan sering menunda tugas**, dengan menggabungkan timer Pomodoro, perencana target belajar (CRUD), dan sistem gamifikasi merawat *Study Buddy* virtual.

## 2. Struktur File Proyek
- `app.py`: Antarmuka utama Streamlit (3 Tab navigasi, timer fokus, toko & lemari aksesoris, metrik, dan grafik).
- `logic.py`: Logika Python murni (10 data awal, CRUD target belajar, pencarian/filter, perhitungan XP, validasi input, dan ekspor JSON).
- `pets.py`: Modul ilustrasi vektor SVG 3 karakter hewan (*Beruang Cokelat, Kucing Oyen, Anjing Bernese*) beserta aksesorisnya.
- `requirements.txt`: Daftar library Python yang dibutuhkan (`streamlit`).

## 3. Cara Menjalankan Aplikasi
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 4. Catatan AI Log Pribadi
1. **Perancangan Konsep & Timer Dasar:** Menggunakan Gemini untuk menyusun kerangka awal timer fokus Pomodoro dengan `st.session_state` agar penghitung mundur berjalan stabil tanpa me-reset data.
2. **Kustomisasi Karakter Study Buddy & Sistem Toko:** Meminta bantuan AI membuat ilustrasi SVG 3 karakter hewan (Beruang, Kucing Oyen, Anjing Bernese) yang disesuaikan dengan referensi gambar pilihan sendiri, lalu mengatur harga aksesoris dan menambahkan fitur lemari untuk memasang/melepas barang.
3. **Pemisahan Modul & Pemenuhan Kriteria Capstone:** Memisahkan fungsi logika CRUD, pencarian/filter *case-insensitive*, validasi input, dan grafik statistik ke dalam `logic.py` agar terpisah rapi dari tampilan UI di `app.py`.

