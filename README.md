# Trio Wek Wek Adventure’s

Game platformer 2D ala Mario Bros (HTML + CSS + JavaScript murni, tanpa library).

## Cara menjalankan
- Cepat: buka `trio-wek-wek-satu-file.html` di browser (semua aset tertanam).
- Versi proyek: buka `index.html` (jangan pindahkan folder `assets/`).
- Online: upload semua isi folder ini ke hosting (GitHub Pages, Netlify, dll).

## Fitur
- 10 karakter (beli dengan koin di Marketplace), 8 level, kunci dan pintu, 2 area per level.
- Senjata terbatas: tameng (H) dan granat (G); temukan di level atau beli di Marketplace.
- Musuh baru: koboi penembak. Tugas berubah seram saat didekati.
- Layar penuh otomatis menyesuaikan HP/laptop (tombol ⛶). Progres dan koin tersimpan di browser (localStorage).

## Struktur
- `index.html`, `style.css`, `game.js` (logika), `assets.js` (daftar aset + ukuran frame animasi)
- `assets/images`, `assets/audio`
- `tools/` skrip Python untuk menyiapkan aset (Pillow, ffmpeg, rembg) dan template `tpl4.html`

## Mengubah game (game.js)
- Karakter: array `CH` (hp, sp kecepatan, jv lompat, cd jeda tembak, dm damage, price harga).
- Harga senjata: fungsi `buy()`. Koin: +1 per koin, + nyawa musuh saat dibunuh, +25 saat level selesai.
- Musuh: objek `ET`; musuh per level: `POOL`; isi level: fungsi `gen()`.

Kontrol: ← → / A D jalan, Spasi / W lompat, J / K tembak, H tameng, G granat, T auto-tembak, Esc jeda.
