#!/usr/bin/env python3
"""Buat site/index.html dari skor-obgyn.html (halaman yang sama dengan aplikasi Android),
ditambah tag untuk iPhone: ikon layar utama, manifest, mode aplikasi, dan service worker offline.

Pakai: python3 bangun-web.py skor-obgyn.html
Lalu naikkan VERSI di site/sw.js, commit, dan push ke main.
"""
import sys, pathlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'skor-obgyn.html').read_text(encoding='utf-8')

def ganti(lama, baru):
    global src
    if lama not in src:
        sys.exit(f'Tidak ditemukan di sumber: {lama!r}')
    src = src.replace(lama, baru, 1)

# maximum-scale=1 mencegah Safari memperbesar layar saat kolom isian disentuh (cubit-zoom tetap bisa).
ganti('<meta name="viewport" content="width=device-width, initial-scale=1">',
      '<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">')
ganti('<meta name="apple-mobile-web-app-capable" content="yes">',
      '<meta name="apple-mobile-web-app-capable" content="yes">\n'
      '<meta name="mobile-web-app-capable" content="yes">\n'
      '<meta name="apple-mobile-web-app-status-bar-style" content="default">\n'
      '<meta name="format-detection" content="telephone=no">\n'
      '<link rel="manifest" href="manifest.webmanifest">\n'
      '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
      '<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">')
ganti('</body>',
      '<script>if("serviceWorker" in navigator){addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))}</script>\n'
      '</body>')

pathlib.Path(__file__).with_name('site').joinpath('index.html').write_text(src, encoding='utf-8')
print('site/index.html dibuat,', len(src.encode()), 'byte')
