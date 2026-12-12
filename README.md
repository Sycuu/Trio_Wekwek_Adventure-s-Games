# Trio Wek Wek Adventure’s

Game platformer 2D ala Mario Bros, dibuat dengan HTML + CSS + JavaScript murni (tanpa library).

## Cara menjalankan
- Cepat: buka `trio-wek-wek-satu-file.html` di browser (semua aset sudah tertanam, tidak perlu file lain).
- Versi proyek: buka `index.html` di browser. Jangan pindahkan folder `assets/`.
- Untuk dipasang di hosting: upload isi folder ini apa adanya (index.html, style.css, game.js, assets.js, folder assets).

## Struktur
- `index.html` : kerangka halaman dan menu
- `style.css`  : tampilan menu, kartu karakter, tombol layar
- `game.js`    : seluruh logika game (fisika, level, musuh, suara)
- `assets.js`  : daftar path gambar/suara dan ukuran frame animasi
- `assets/images`, `assets/audio` : gambar dan suara
- `tools/`     : skrip Python (Pillow + ffmpeg) untuk menyiapkan aset dari file mentah; `tpl3.html` adalah template versi satu file

## Mengubah game (di game.js)
- Karakter pemain: array `CH` (nyawa `hp`, kecepatan `sp`, lompat `jv`, jeda tembak `cd`, damage `dm`).
- Musuh: objek `ET` (nyawa, ukuran, kecepatan). Musuh tiap level: array `POOL`.
- Level: fungsi `gen(L,cave)` (panjang level, jumlah duri, peti, platform, musuh).
- Nama level: `FN`. Warna langit tiap level: `TINT`.
- Mengganti gambar/suara: timpa file di `assets/` dengan nama sama (ukuran frame animasi ada di assets.js).

Kontrol: ← → / A D jalan, Spasi / W lompat, J / K tembak, T auto-tembak, Esc jeda. Di HP pakai tombol layar.
