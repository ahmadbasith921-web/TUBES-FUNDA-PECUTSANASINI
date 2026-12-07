# PecutSanaSini — Deteksi Komponen & Warna Gelang Resistor

Aplikasi web berbasis **Python**, **Streamlit**, **YOLO (Ultralytics)**, dan **OpenCV** untuk mendeteksi komponen elektronika secara otomatis melalui unggahan foto maupun kamera, menyusun rekapitulasi jumlah komponen (*Bill of Materials*), serta membaca kode warna gelang resistor untuk mengestimasi nilai hambatannya dalam satuan Ohm (Ω, kΩ, MΩ).

---

## Fitur Utama

- **Dual Input Gambar: Mendukung unggah foto** (`JPG`, `JPEG`, `PNG`) dan pengambilan gambar langsung melalui **Kamera / Webcam**.
- **Pengaturan Confidence Threshold:** Pengguna dapat mengatur batas minimum keyakinan deteksi YOLO melalui slider di sidebar (`0.10` – `1.00`, default `0.60`).
- **Visualisasi & Rekapitulasi Komponen:** Menampilkan hasil deteksi *bounding box* di kolom kiri serta tabel jumlah setiap komponen yang terdeteksi di kolom kanan.
- **Pembacaan Nilai Resistor Otomatis:** Setiap objek berlabel resistor dipotong (*crop*) otomatis, dianalisis warna gelangnya menggunakan ruang warna HSV pada modul `Otakdipake.py`, lalu dihitung estimasi nilai resistansi (4 gelang) beserta toleransinya.
- **Penanganan Error & Edge Case:** Memberikan pesan peringatan terstruktur jika model tidak ditemukan, tidak ada komponen terdeteksi, gelang warna kurang jelas, atau urutan warna tidak valid.

---

## Struktur Proyek

```text
TUBES-FUNDA-PECUTSANASINI/
├── app.py                  # Aplikasi utama Streamlit (UI, input foto/kamera, inferensi YOLO, tampilan rekap)
├── Otakdipake.py           # Modul OpenCV untuk deteksi gelang warna HSV dan konversi nilai Ohm
├── models/
│   └── best.pt             # File checkpoint / bobot model YOLO (format biner, sudah tersedia di repo)
├── requirements.txt        # Daftar library Python yang dibutuhkan
└── README.md               # Dokumentasi cara instalasi dan penggunaan aplikasi
```

---

## Prasyarat & Library

- **Python:** `3.15.2`
- **Git**
- **Daftar Library (`requirements.txt`):**
  - `streamlit` — Antarmuka aplikasi web interaktif
  - `ultralytics` — Framework inferensi model YOLO
  - `opencv-python-headless` — Pemrosesan gambar, rotasi crop, konversi HSV, dan deteksi kontur warna
  - `numpy` — Pengolahan array citra
  - `pandas` — Penyajian tabel rekapitulasi komponen dan pembacaan resistor
  - `Pillow` — Pembacaan dan konversi format citra input (`RGB`)

---

## Cara Instalasi dan Menjalankan Aplikasi

1. **Clone repository**
   ```bash
   git clone [https://github.com/ahmadbasith921-web/TUBES-FUNDA-PECUTSANASINI.git](https://github.com/ahmadbasith921-web/TUBES-FUNDA-PECUTSANASINI.git)
   cd TUBES-FUNDA-PECUTSANASINI
   ```

2. **Buat dan aktifkan virtual environment (disarankan)**
   ```bash
   python -m venv venv
   ```
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

3. **Install seluruh library dari `requirements.txt`**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verifikasi artefak model YOLO**
   File model hasil *training* (`models/best.pt`) sudah tersedia langsung di dalam folder `models/` pada repository ini. *(Catatan: File `.pt` berformat biner sehingga memang tidak dapat dibuka sebagai teks di GitHub/VS Code, namun akan dimuat otomatis oleh `app.py`.)*

5. **Jalankan aplikasi Streamlit**
   ```bash
   streamlit run app.py
   ```
   Browser akan terbuka otomatis pada alamat lokal (umumnya `http://localhost:8501`).

---

## Cara Pengujian (Skenario Normal & Edge Case)

### 1. Skenario Normal
1. Jalankan aplikasi, lalu pilih sumber gambar **Upload Foto** atau **Kamera / Webcam** pada sidebar.
2. Gunakan nilai default *Confidence Threshold* (`0.60`) atau sesuaikan dengan kondisi gambar.
3. Unggah foto komponen elektronika (khususnya resistor dengan pencahayaan terang dan posisi fokus) berformat `.jpg`, `.jpeg`, atau `.png`.
4. **Hasil yang diharapkan:**
   - Kolom kiri menampilkan gambar lengkap dengan *bounding box* dan label deteksi.
   - Kolom kanan menampilkan tabel **Rekapitulasi Komponen** dan tabel **Pembacaan Nilai Resistor** (urutan gelang terbaca dan estimasi nilai Ohm).

### 2. Skenario Edge Case
- **File model tidak ditemukan:** Jika `models/best.pt` dipindahkan/dihapus, aplikasi berhenti secara aman dan menampilkan pesan error: `"Model 'models/best.pt' belum ditemukan. Pastikan file hasil training sudah ditaruh di folder models/."`
- **Gambar tanpa objek komponen:** Unggah gambar kosong atau objek non-elektronika; aplikasi menampilkan peringatan: `"Tidak ada komponen elektronika yang terdeteksi."`
- **Gelang resistor buram atau terlalu jauh:** Jika kurang dari 3 gelang terdeteksi oleh `Otakdipake.py`, kolom estimasi menampilkan pesan: `"Gelang kurang jelas, coba foto lebih dekat"`.
- **Urutan warna tidak valid:** Jika warna pengali/toleransi (seperti Emas) terbaca pada posisi digit 1 atau 2, kolom estimasi menampilkan pesan: `"Urutan warna tidak valid"`.
- **Format file tidak didukung:** Unggah file selain `JPG`, `JPEG`, atau `PNG` akan ditolak otomatis oleh filter `st.file_uploader`.

---

## Keterbatasan Saat Ini

- Deteksi warna gelang resistor menggunakan rentang nilai HSV statis untuk 9 warna (Hitam, Cokelat, Merah, Oranye, Kuning, Hijau, Biru, Ungu, Emas) sehingga akurasi pembacaan dipengaruhi pencahayaan, bayangan, dan jarak foto.
- Perhitungan nilai resistansi saat ini difokuskan untuk resistor 4 gelang (rentang HSV untuk warna Abu, Putih, dan Perak belum diaktifkan pada `Otakdipake.py`).

---

## Anggota Tim — PECUTSANASINI

- **[Ahmad Baasith Muttaqin]** — `[101032500094]`
- **[Muhammad Labib Rozin Assulasy]** — `[101032500002]`
- **[Andi Adam Alfatih]** — `[101032500210]`
- **[Rizky Langit Adavi]** — `[10103253002]` 

---