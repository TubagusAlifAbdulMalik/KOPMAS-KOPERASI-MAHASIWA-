# KOPMAS Polimedia

Aplikasi web koperasi mahasiswa (Python OOP: `Flask`, `mysql-connector-python`, `abc`).
Saat dijalankan, aplikasi otomatis terbuka di **Google Chrome** (bukan jendela GUI desktop).

## Menjalankan
1. Nyalakan MySQL (XAMPP / Laragon).
2. `pip install -r requirements.txt`
3. `python main.py` : database `kopmas`, tabel, dan data contoh dibuat otomatis, lalu Chrome terbuka di
   `http://127.0.0.1:8000`. Tekan `Ctrl+C` di terminal untuk menghentikan server.
   (Alternatif manual: import `kopmas.sql` lewat phpMyAdmin.)

Jika Chrome tidak ditemukan, aplikasi dibuka di browser bawaan sistem. Alamat tetap bisa dibuka manual.

Pengaturan lewat variabel lingkungan:
- Database: `KOPMAS_DB_HOST`, `KOPMAS_DB_PORT`, `KOPMAS_DB_USER`, `KOPMAS_DB_PASSWORD`, `KOPMAS_DB_NAME`
  (bawaan `localhost:3306`, user `root`, password kosong).
- Server web: `KOPMAS_HOST` (bawaan `127.0.0.1`), `KOPMAS_PORT` (bawaan `8000`), `KOPMAS_SECRET_KEY`.

Data contoh: anggota, produk, simpanan, dan 60 hari transaksi peragaan dibuat otomatis agar grafik terisi
(matikan transaksi peragaan dengan `KOPMAS_DEMO=0` sebelum database pertama kali dibuat).

Akun contoh: `admin` / `admin123`, `pegawai` / `pegawai123` (password disimpan ter-hash SHA-256).

## Alur aplikasi
1. **Landing page** (`/`): halaman pengantar publik dengan tombol **Masuk**.
2. **Login** (`/login`): setelah berhasil, diarahkan ke **Dashboard** (atau ke halaman yang tadi dituju).
3. **Dashboard** (`/dashboard`): kartu ringkasan, grafik penjualan (7 hari / 30 hari / 12 bulan), donut per kategori,
   aktivitas & transaksi terbaru, akses cepat. Isinya mengikuti peran (`User.AKSES` di `models/user.py`):
   Admin melihat seluruh koperasi (plus simpanan & stok menipis); Pegawai hanya melihat transaksinya sendiri.
   Akses langsung lewat URL ke menu yang tidak diizinkan ditolak (403).

| Menu | Admin | Pegawai |
|---|---|---|
| Kelola Pegawai | ya | - |
| Anggota & Simpanan | ya | ya |
| Produk & Stok | ya | - |
| Kasir / Penjualan | ya | ya |
| Laporan | ya | - |

## Struktur
- `main.py` : titik masuk; menyiapkan database, menyalakan server, membuka Chrome
- `app.py` : pabrik aplikasi Flask (registrasi halaman, penanganan error)
- `database.py` & `kopmas.sql` : koneksi MySQL, skema relasional, migrasi, data contoh
- `models/` : kelas OOP (`User`, `Anggota`, `Simpanan`, `Produk`, `Keranjang`, `Pembeli`, `Transaksi`)
- `views/` : route per modul (`auth`, `dashboard`, `crud`, `simpanan`, `kasir`, `laporan`)
- `templates/`, `static/style.css`, `static/charts.js` (grafik SVG tanpa library), `static/app.js` : tampilan (tema ungu-indigo, aksen pink)

## Pembagian modul
1. `views/auth.py` + konfigurasi `pegawai` di `views/crud.py` : login dan CRUD pegawai (Admin)
2. konfigurasi `anggota` di `views/crud.py` + `views/simpanan.py` : CRUD anggota + CRUD simpanan pokok/wajib/sukarela
3. konfigurasi `produk` di `views/crud.py` : CRUD produk, harga, stok & status ketersediaan
4. `views/kasir.py` : kasir, keranjang, diskon anggota 5%, pengurangan stok otomatis, bayar langsung / antrean pesanan
5. `views/laporan.py` : antrean pesanan (`Menunggu -> Dikerjakan -> Selesai`), pelunasan/pembatalan pesanan, riwayat penjualan, rekap simpanan, stok menipis, pendapatan

## Konsep OOP
- Encapsulation: atribut privat + getter/setter bervalidasi di seluruh `models/`
- Inheritance + abstraksi: `Simpanan` (ABC) -> `SimpananPokok/Wajib/Sukarela`; `Pembeli` (ABC) -> `PembeliUmum/PembeliAnggota`
- Polymorphism: `validasi(jumlah)` & `hitung_biaya(jumlah)` pada `Simpanan`; `hitung_diskon(subtotal)` & `hitung_biaya(subtotal)` pada `Pembeli` (diskon anggota 5%)
