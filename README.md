# PecutSanaSini — Deteksi Komponen & Warna Gelang Resistor

Aplikasi web berbasis **Python**, **Streamlit**, **YOLO (Ultralytics)**, dan **OpenCV** untuk mendeteksi komponen elektronika secara otomatis melalui unggahan foto maupun kamera, menyusun rekapitulasi jumlah komponen (*Bill of Materials*), serta membaca kode warna gelang resistor untuk mengestimasi nilai hambatannya dalam satuan Ohm (Ω, kΩ, MΩ).
---

## Apa Aja yang Bisa Dilakukan Aplikasi Ini?

- **Bisa Upload Foto atau Pakai Kamera:** Tinggal pilih di sidebar mau unggah gambar (`JPG`, `JPEG`, `PNG`) atau foto langsung lewat webcam.
- **Atur Sensitivitas Deteksi:** Ada slider *Confidence Threshold* (`0.10` – `1.00`, default `0.60`) buat ngatur seberapa "yakin" model YOLO sebelum menandai suatu objek.
- **Rekap Jumlah Komponen:** Di layar sebelah kiri muncul gambar hasil deteksi (ada kotak/labelnya), sedangkan di sebelah kanan langsung muncul tabel rekap jumlah tiap komponen.
- **Baca Warna Gelang Resistor:** Kalau ada resistor yang terdeteksi, bagian resistornya bakal di-*crop* otomatis, lalu dikirim ke `Otakdipake.py` untuk dibaca warna gelangnya (metode HSV OpenCV) dan dihitung estimasi nilai hambatannya (Ω, kΩ, MΩ) untuk resistor 4 gelang.
- **Ada Peringatan Kalau Ada Masalah:** Aplikasi nggak langsung *error* mendadak kalau file model belum ketemu, nggak ada komponen di foto, atau warna gelangnya kurang kebaca—nanti bakal muncul pesan info/peringatan yang jelas.

---

## Isi Folder Proyek

```text
TUBES-FUNDA-PECUTSANASINI/
├── app.py              # Kode utama web Streamlit (tampilan, input gambar, jalankan YOLO)
├── Otakdipake.py       # Kode OpenCV buat baca warna gelang resistor & hitung nilai Ohm
├── models/
│   └── best.pt         # File bobot model YOLO hasil training (sudah include di repo)
├── requirements.txt    # Daftar library Python yang dipakai
└── README.md           # Panduan proyek yang lagi kamu baca ini
```

---

## Kebutuhan & Library

- **Python:** `3.15.2`
- **Git**
- **Library yang dipakai (ada di `requirements.txt`):**
  - `streamlit` — bikin tampilan web langsung dari Python
  - `ultralytics` — jalanin model deteksi objek YOLO
  - `opencv-python-headless` — olah gambar, putar posisi crop resistor, dan deteksi warna HSV
  - `numpy` — bantu olah data array gambar
  - `pandas` — tampilkan hasil rekap dan perhitungan dalam bentuk tabel
  - `Pillow` — buka dan ubah format gambar input ke RGB

---

## Cara Coba di Laptop Sendiri

1. **Clone repo ini dulu**
   ```bash
   git clone [https://github.com/ahmadbasith921-web/TUBES-FUNDA-PECUTSANASINI.git](https://github.com/ahmadbasith921-web/TUBES-FUNDA-PECUTSANASINI.git)
   cd TUBES-FUNDA-PECUTSANASINI
   ```

2. **Bikin dan aktifkan virtual environment (biar library nggak bentrok)**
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

3. **Install semua library dari `requirements.txt`**
   ```bash
   pip install -r requirements.txt
   ```

4. **Cek file model YOLO**
   File `best.pt` sudah ada langsung di dalam folder `models/` (`models/best.pt`). File ini bentuknya biner jadi memang nggak bisa dibuka sebagai teks di VS Code atau GitHub, tapi otomatis terbaca pas aplikasi dijalankan.

5. **Jalankan aplikasinya**
   ```bash
   streamlit run app.py
   ```
   Nanti browser bakal otomatis kebuka (biasanya di `http://localhost:8501`).

---

## Cara Ngetes Aplikasi

### Skenario Normal
1. Pilih mode **Upload Foto** atau **Kamera / Webcam** di sidebar sebelah kiri.
2. Biarkan slider *Confidence Threshold* di `0.60` (atau geser kalau mau lebih sensitif/ketat).
3. Masukkan foto komponen elektronika (coba pakai foto resistor yang terang dan fokus) berformat `.jpg`, `.jpeg`, atau `.png`.
4. Cek hasilnya: kolom kiri memunculkan kotak deteksi, dan kolom kanan menampilkan tabel jumlah komponen plus tabel hasil pembacaan gelang resistor.

### Skenario Edge Case (Uji Kondisi Error / Tidak Ideal)
- **File `models/best.pt` hilang/dipindah:** Aplikasi langsung berhenti aman dan memunculkan pesan merah `"Model 'models/best.pt' belum ditemukan..."`.
- **Foto kosong / bukan komponen:** Upload foto benda lain (misal meja kosong), nanti muncul peringatan `"Tidak ada komponen elektronika yang terdeteksi."`
- **Foto resistor kejauhan atau buram:** Kalau gelang yang kebaca kurang dari 3, di tabel estimasi bakal tertulis `"Gelang kurang jelas, coba foto lebih dekat"`.
- **Urutan warna kebaca aneh:** Misalnya warna Emas kebaca di posisi gelang 1 atau 2, nanti muncul keterangan `"Urutan warna tidak valid"`.
- **Upload file selain gambar:** File seperti `.pdf` atau `.txt` otomatis ditolak karena filter input cuma mengizinkan `JPG/JPEG/PNG`.

---

## Catatan & Keterbatasan (Masih Tahap Belajar)

- Pembacaan warna gelang resistor masih memakai rentang warna HSV manual untuk 9 warna (Hitam, Cokelat, Merah, Oranye, Kuning, Hijau, Biru, Ungu, Emas). Jadi hasil pembacaannya masih cukup sensitif sama cahaya lampu, bayangan, dan jarak kamera.
- Saat ini baru fokus ke resistor 4 gelang; warna Abu, Putih, dan Perak belum dimasukkan ke rentang deteksi HSV di `Otakdipake.py`.

---

## Anggota Tim — PECUTSANASINI

- [Ahmad Baasith Muttaqin] — 101032500094
- [Muhammad Labib Rozin Assulasy] — 101032500002
- [Andi Adam Alfatih] — 101032500210
- [Rizky Langit Adavi] — 10103253002

---