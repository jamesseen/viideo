# Merantau, Episode 1
1. Buat repo GitHub, unggah isi zip ini (termasuk folder .github).
   Termux: unzip merantau.zip -d merantau; cd merantau; git init; git add -A; git commit -m ep1; lalu push ke repo kosong Anda.
2. Tab Actions > render > Run workflow > preview.
3. Unduh artifact "episode1". Jika cocok, jalankan lagi dengan mode final.

Catatan:
- Repo publik: menit Actions gratis. Repo privat: kuota bulanan bisa habis dalam satu render.
- Mode final bisa melewati batas 6 jam per job; bila gagal, perbanyak chunk (matrix dan --of).
- Naskah ada di cerita.py. Periksa lisensi model Supertonic sebelum monetisasi.
