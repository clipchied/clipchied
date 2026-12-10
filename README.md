# ClipChied — Facebook & TikTok Downloader

## Deploy ke Render (subdomain gratis)

1. Buat akun GitHub dan Render.
2. Buat repository GitHub baru bernama `clipchied`.
3. Upload semua isi folder project ini ke repository (jangan upload file ZIP sebagai satu file).
4. Di Render, pilih **New + → Blueprint** atau **New + → Web Service**, lalu hubungkan repository `clipchied`.
5. Jika memakai Web Service manual:
   - Runtime: Python
   - Build command: `pip install -r requirements.txt`
   - Start command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 120`
6. Tunggu deployment selesai. Render akan memberi alamat `https://clipchied.onrender.com` (nama bisa berubah jika sudah dipakai).
7. Buka URL tersebut dan tes halaman utama serta `/health`.

## Catatan penting
- Paket ini adalah starter project. Unduhan tidak dijamin berfungsi untuk semua tautan; platform dapat mengubah sistem, membatasi akses, atau memerlukan autentikasi.
- Jangan gunakan untuk mengakses konten privat, melewati kontrol akses, atau mengambil konten tanpa izin.
- Untuk publikasi produksi, tambahkan rate limiting, batas pemakaian, pemantauan, batas disk, dan proteksi SSRF/egress. Endpoint downloader berisiko disalahgunakan jika dibuka ke publik.
- Render free web services dapat spin down setelah tidak aktif dan memiliki keterbatasan sumber daya/penyimpanan sementara.

## Persiapan AdSense
Website belum otomatis disetujui AdSense. Sebelum mendaftar:
- Pakai domain/URL publik yang stabil dan pastikan semua halaman berfungsi.
- Ganti alamat email `admin@example.com` pada halaman dengan email kontak sungguhan.
- Lengkapi kebijakan privasi dan ketentuan penggunaan sesuai praktik data/iklan yang benar.
- Tambahkan halaman Tentang dan Kontak yang informatif.
- Pastikan situs memiliki konten orisinal yang bermanfaat, navigasi jelas, dan tidak melanggar hak cipta atau kebijakan Google.
- Jangan memasang kode iklan sebelum akun dan situs disetujui.
- Periksa kebijakan Google AdSense terbaru, khususnya konten berhak cipta dan layanan yang memfasilitasi unduhan.
