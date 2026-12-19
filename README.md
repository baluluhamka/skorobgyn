# Skor ObGyn – versi web (iPhone)

Kalkulator Skor Obstetri dan Ginekologi oleh dr. Hamka Balulu, versi web yang bisa dipasang di iPhone lewat Safari ("Tambahkan ke Layar Utama") dan tetap jalan tanpa internet.

Halaman ini sama dengan aplikasi Android (repo `skor-endo`), ditambah ikon layar utama, manifest, dan service worker offline.

## Memperbarui
1. `python3 bangun-web.py skor-obgyn.html` (sumber terbaru dari Project).
2. Naikkan `VERSI` di `site/sw.js` agar iPhone mengambil versi baru.
3. Commit dan push ke `main`. Workflow "Terbitkan web" menerbitkan ke GitHub Pages.

## Memasang di iPhone
1. Buka tautan GitHub Pages di **Safari**.
2. Ketuk tombol **Bagikan** (kotak dengan panah ke atas), pilih **Tambahkan ke Layar Utama**, lalu **Tambah**.
3. Buka sekali saat masih ada internet; setelah itu ikon Skor ObGyn bisa dipakai offline.
