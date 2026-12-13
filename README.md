# Trio Wek Wek Adventure's

Game platformer 2D bertema petualangan, dibuat menggunakan HTML, CSS, dan JavaScript murni tanpa library tambahan.

## Menjalankan game

### Versi proyek (disarankan untuk pengembangan)

1. Ekstrak folder proyek.
2. Buka folder `trio-wek-wek-project` di VS Code.
3. Jalankan `index.html` menggunakan browser atau ekstensi Live Server.
4. Jangan memindahkan folder `assets`, karena file HTML dan JavaScript memuat aset dari folder tersebut.

### Versi satu file

Buka `trio-wek-wek-satu-file.html` langsung di browser. Gambar dan audio sudah disematkan ke dalam file sehingga tidak memerlukan folder `assets`.

## Struktur folder

```text
trio-wek-wek-project/
├── index.html                  # Struktur halaman, menu, dan elemen game
├── style.css                   # Seluruh aturan tampilan halaman
├── assets.js                   # Daftar aset dan metadata ukuran sprite
├── game.js                     # Logika permainan
├── assets/
│   ├── images/                 # Sprite, latar, tombol, dan ilustrasi
│   └── audio/                  # Musik latar dan efek suara
├── tools/
│   ├── tpl3.html               # Template pembuat versi satu file
│   ├── prep.py                 # Skrip persiapan aset tahap awal
│   ├── prep2.py                # Skrip persiapan aset tahap kedua
│   └── prep3.py                # Skrip persiapan aset tahap ketiga
└── trio-wek-wek-satu-file.html # Hasil distribusi mandiri
```

## Bagian kode yang biasa diubah

- **Karakter pemain:** array `CH` di `game.js` (nyawa, kecepatan, kekuatan lompatan, dan jeda serangan).
- **Musuh:** objek `ET` dan daftar `POOL` di `game.js`.
- **Level:** fungsi `gen()` serta daftar `FN` dan `TINT` di `game.js`.
- **Aset:** daftar `A` di `assets.js`; ukuran frame sprite juga dicatat di sana.
- **Tampilan:** ubah `style.css`.
- **Susunan menu dan elemen halaman:** ubah `index.html`.

## Kontrol

- Bergerak: `←` / `→` atau `A` / `D`
- Melompat: `Spasi` atau `W`
- Menembak: `J` / `K`
- Auto-tembak: `T`
- Jeda: `Esc`
- Perangkat layar sentuh: gunakan tombol yang tampil di layar.

## Catatan

Folder `tools` berisi skrip historis untuk mengolah aset dari berkas sumber mentah. Skrip tersebut menggunakan lokasi berkas sumber lokal yang tidak disertakan dalam paket ini, sehingga tidak diperlukan untuk menjalankan game. Untuk pengembangan sehari-hari, gunakan `index.html`, `style.css`, `assets.js`, dan `game.js` sebagai sumber utama.
