# SOMNIA — Better Sleep, Better Tomorrow

SOMNIA adalah aplikasi pendamping kebiasaan tidur berbasis Django. Aplikasi ini membantu pengguna mencatat sesi tidur dan suasana hati, mengatur preferensi, serta meninjau pola dari data yang mereka masukkan sendiri. Aplikasi tidak mengukur tahap tidur atau menyediakan diagnosis medis.

## Menjalankan di Windows

1. Pastikan Python 3.10+ tersedia.
2. Dari PowerShell, masuk ke folder proyek:

   ```powershell
   cd C:\Users\user\Documents\SOMNIA-WEB
   ```

3. Aktifkan virtual environment yang sudah disiapkan atau buat kembali:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   Jika belum ada environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Pasang dependensi, siapkan database, lalu jalankan server:

   ```powershell
   python -m pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```

5. Buka http://127.0.0.1:8000/.

Buat akun lewat halaman **Mulai gratis**. Untuk akses admin, jalankan `python manage.py createsuperuser`. Email reset password dicetak di terminal karena proyek menggunakan backend email console untuk pengembangan lokal.

## Fitur

- Autentikasi Django: registrasi, login, logout, dan alur reset password.
- Dashboard personal yang membaca ringkasan tidur, target, dan mood dari SQLite.
- Tracking sesi tidur manual, timer sesi berjalan, histori, dan ringkasan durasi.
- Jurnal dan mood dengan aktivitas sebelum tidur, detail, edit, dan hapus.
- Preferensi tidur, target durasi, waktu tidur/bangun, dan pengaturan pengingat.
- Rutinitas wind-down, latihan napas berpandu, serta soundscape lokal berbasis Web Audio.
- Insight mingguan/bulanan dan grafik berdasarkan sesi tidur yang tercatat.
- Tampilan responsif dan halaman 404.

## Catatan deployment

Konfigurasi bawaan ditujukan untuk pengembangan lokal (`DEBUG=True`, SQLite, dan secret key development). Sebelum deployment, pindahkan `SECRET_KEY` ke environment variable, nonaktifkan DEBUG, tetapkan host yang benar, konfigurasikan HTTPS/email, dan gunakan penyimpanan database yang sesuai kebutuhan produksi.
