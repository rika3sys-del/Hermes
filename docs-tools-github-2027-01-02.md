# Tools GitHub baru — cek 2027-01-02

Aturan Rika 2027-01-02: selalu masukkan tool GitHub baru tiap
ada update/upgrade relevan; yang gratis, ringan tanpa GPU, dan
lolos audit dipasang + dites; yang GPU/berbayar/berisiko
dikatalogkan saja dengan alasan.

## Dikatalogkan, BELUM dipasang: Kinocut 2.6.1
- Repo: https://github.com/KyaniteLabs/kinocut — editor video
  lokal untuk agen AI (MCP server + CLI `kino` + klien Python)
  di atas FFmpeg: potong, gabung, caption, resize vertikal,
  cek kualitas (frame hitam, keheningan, loudness), "video
  receipt". Lisensi Apache-2.0, gratis, tanpa akun/upload/
  kredit, butuh Python 3.11+ dan FFmpeg di PATH. Rilis 2.6.1
  terbit 2026-12-29; 340 bintang saat dibaca 2 Januari 2027.
- Relevansi: mempercepat jasa edit video pendek
  (`cuan-jasa-edit-video-pendek`) dan potong ulang video
  affiliate sendiri tanpa render AI/limit video.
- Alasan belum dipasang: paket unduhannya gagal cek risiko
  eksekusi di lingkungan ini, jadi tidak dipasang, tidak
  diekstrak, dan tidak dijalankan. Permukaan fiturnya juga
  besar (210 tool MCP mode penuh, pendamping Chrome, mode
  HTTP) sehingga butuh audit kode yang lebih dalam dulu.
  Keputusan pasang/tidak ada di Rika; sampai itu, katalog saja.
- Alternatif yang juga dilihat run ini, tidak dipasang:
  OpenVibeCut (AGPL-3.0, butuh Node 22 + Chrome desktop +
  agen coding) — lebih berat untuk kebutuhan sekarang.
  https://github.com/manoswe/OpenVibeCut

## Dipasang + dites: HyperFrames 0.10.86
- Repo: https://github.com/heygen-com/hyperframes — framework
  open-source HeyGen menulis video sebagai HTML/CSS/animasi
  seekable lalu render MP4 lokal lewat headless Chrome +
  FFmpeg. Lisensi Apache-2.0, gratis, tanpa GPU, Node >=22.19.
  Saat dibaca 2 Januari 2027: 118.210 bintang, diperbarui
  2027-01-01. Paket npm `hyperframes` versi 0.10.86.
- Relevansi: video undangan digital, poster produk bergerak,
  dan video edukasi kartun dari HTML sendiri — tanpa render
  AI dan tanpa kena limit video; teks/angka bisa diganti
  per produk dari data.
- Audit sebelum pasang: lisensi Apache-2.0 terbaca di repo,
  tanpa akun/token untuk CLI lokal, tidak auto-join/spam/
  cookie import. Telemetri CLI bisa dimatikan dan di
  lingkungan ini mati secara bawaan wilayah.
- Hasil tes nyata 2027-01-02: terpasang lokal di
  `~/workspace/tools-animasi/hyperframes-test/`
  (81 paket, 27 detik), `hyperframes --help` dan `doctor`
  jalan, proyek contoh portrait `contoh-undangan` dibuat dan
  `lint` lolos 0 error/0 peringatan. Render MP4 BELUM lolos
  di lingkungan ini: Chrome sistem menolak jalan sendiri
  (kebijakan WebGL Hatch) dan unduhan Chrome bawaan butuh
  ±512 MB di /tmp yang hanya tersisa ±509 MB. Jadi statusnya
  terpasang + lint terbukti, render menunggu ruang/cache
  Chrome yang layak — belum dijanjikan sebagai jalur render
  produksi sampai MP4 contoh benar-benar keluar.

## Dipasang + dites: qrcodegen (nayuki/QR-Code-generator)
- Repo: https://github.com/nayuki/QR-Code-generator —
  pustaka pembuat QR Code MIT (Java/TypeScript/Python/Rust/
  C++/C), 6.885 bintang, diperbarui 2027-01-01 saat dibaca
  2 Januari 2027. Paket Python di PyPI: `qrcodegen`.
- Relevansi: QR menu/price list UMKM, QR grup di ebook/poster,
  dan QR katalog — dibuat lokal tanpa layanan pemendek tautan
  berbayar/beriklan yang bisa kedaluwarsa.
- Audit sebelum pasang: lisensi MIT terbaca di halaman proyek
  (https://www.nayuki.io/page/qr-code-generator-library),
  pustaka murni tanpa akun/token/jaringan, tidak auto-join/
  spam/cookie import, ringan tanpa GPU.
- Hasil tes nyata 2027-01-02: terpasang di
  `~/workspace/tools-animasi/venv`, QR untuk tautan grup
  publik dibuat jadi PNG 370x370
  (`~/workspace/tools-animasi/tes-qr-menu.png`, 29 modul,
  koreksi galat MEDIUM). Status: siap pakai untuk QR menu.

## Dipasang + dites: RapidFuzz 4.0.1
- Repo: https://github.com/rapidfuzz/RapidFuzz — pustaka
  pencocokan teks mirip (fuzzy string matching) Python,
  4.277 bintang, diperbarui 2027-01-01 saat dibaca
  2 Januari 2027. Lisensi MIT terbaca di repo.
- Relevansi: cek deskripsi produk marketplace antar-SKU tidak
  terlalu mirip/duplikat untuk jasa deskripsi produk
  (`cuan-jasa-deskripsi-produk-marketplace`), dan cek tulisan
  tidak menyalin listing kompetitor.
- Audit sebelum pasang: lisensi MIT, pustaka lokal tanpa
  akun/token/jaringan saat dipakai, tidak auto-join/spam/
  cookie import, ringan tanpa GPU (wheel Python).
- Hasil tes nyata 2027-01-02: terpasang di
  `~/workspace/tools-animasi/venv` (rapidfuzz 4.0.1), dua
  deskripsi lampu yang nyaris sama skor kemiripan token 97,1,
  deskripsi lampu vs kursi roda 46,1. Status: siap pakai,
  ambang tulis ulang di skill dipatok 85.

## Dikatalogkan, BELUM dipasang: PicLite 2.2.8
- Repo: https://github.com/amiaoapp/PicLite — meja kerja
  lokal kompresi gambar/GIF + pembuatan cover + MCP, 1.330
  bintang, diperbarui 2027-01-01, versi 2.2.8 rilis
  2026-12-20, lisensi GPL-3.0.
- Relevansi: kompres foto produk marketplace dan cover video.
- Alasan belum dipasang: berat untuk kebutuhan sekarang
  (Node >=22.13 + aplikasi desktop Tauri/Rust, pemantauan
  clipboard/folder di latar belakang), sementara Pillow yang
  sudah terpasang menutup resize/kompres dasar. Katalog saja;
  tinjau lagi bila kebutuhan cover/kompres batch naik.
- Alternatif yang juga dilihat run ini, tidak dipasang:
  PressIt (AliReza99/pressit, MIT) — 0 bintang dan belum
  diperbarui sejak 2026-10-27, belum cukup terbukti.

## Dipasang + dites: wa-sticker-formatter 5.0.0
- Repo: https://github.com/AlenVelocity/wa-sticker-formatter —
  pustaka Node membuat stiker WhatsApp dari gambar/GIF/video
  dengan metadata nama paket/penulis/emoji, keluaran WebP
  512x512 di bawah batas ukuran WhatsApp. Lisensi MIT terbaca
  di `package.json` repo (versi repo 5.1.0; versi terbit npm
  terbaru 5.0.0, itu yang dipasang). Butuh Node >=20.9.
- Relevansi: konversi paket stiker jasa UMKM
  (`cuan-jasa-stiker-wa-telegram-umkm`) dan stiker promosi
  grup/toko sendiri, lokal tanpa aplikasi premium.
- Audit sebelum pasang: lisensi MIT, dependensi hanya
  `sharp` + `node-webpmux` (ffmpeg-static opsional untuk
  video), tanpa akun/token/jaringan saat dipakai, tidak
  auto-join/spam/cookie import, ringan tanpa GPU. Ia hanya
  membuat file — tidak login/mengirim ke WhatsApp siapa pun.
- Hasil tes nyata 2027-01-02: terpasang di
  `~/workspace/tools-animasi/sticker-test/` (11 paket),
  gambar contoh 800x600 dikonversi jadi WebP 512x512
  sebesar 1.024 byte (`tes-stiker.webp`), jauh di bawah
  batas ±100 KB stiker diam. Status: siap pakai untuk
  paket statis; stiker animasi/video belum dites.

## Dikatalogkan, TIDAK dipasang: ekstensi stiker audio WhatsApp Web
- Contoh: https://github.com/xaviermsd/whatsapp-audio-stickers-india
  dan https://github.com/KaraBala10/whatsapp-audio-stickers —
  ekstensi Chrome/Firefox tidak resmi yang menyuntik panel ke
  WhatsApp Web untuk membuat/mengirim stiker bersuara, MIT,
  lokal tanpa server menurut README-nya.
- Alasan tidak dipasang: berjalan di dalam sesi WhatsApp Web
  akun asli dan mengirim atas nama akun itu — permukaan risiko
  akun (checkpoint/ban) tidak sebanding untuk jasa stiker,
  dan fitur stiker audio sendiri masih beta menurut README
  wa-sticker-formatter. Katalog saja; jalur file lokal di atas
  cukup dan aman.
- Alternatif lain yang dilihat run ini, tidak dipasang:
  sticker-lab (https://github.com/Tripoid/sticker-lab, MIT)
  membuat 18 stiker animasi dari satu prompt, tetapi wajib
  API key model gambar berbayar per generasi — melanggar
  gratis-dulu; tinjau lagi bila ada model gambar gratis yang
  layak.

## Dipasang + dites: Rowfox 0.7.8
- Repo: https://github.com/danielfullsite/rowfox — CLI lokal
  Python 3.10+ membandingkan CSV/TSV/JSON/Excel draf vs sumber
  per kunci unik, menangkap baris hilang/berubah walau total
  sama. Lisensi MIT, tanpa API key, nol dependensi runtime
  untuk CSV/TSV/JSON. Sangat baru: diperbarui 2027-01-02,
  bintang masih 1-2 saat dibaca — perlakukan sebagai alat
  bantu cek, bukan satu-satunya pagar.
- Relevansi: jasa kelola katalog marketplace
  (`cuan-jasa-kelola-katalog-marketplace-umkm`) — cek harga
  SKU tidak berubah diam-diam antara katalog sumber klien
  dan draf perbaikan sebelum klien unggah.
- Audit sebelum pasang: lisensi MIT terbaca, lokal tanpa
  akun/token/jaringan untuk compare, tidak auto-join/spam/
  cookie import, ringan tanpa GPU. Mode MCP tidak dipakai.
- Hasil tes nyata 2027-01-02: terpasang di
  `~/workspace/tools-animasi/venv` (rowfox 0.7.8), katalog
  contoh 3 SKU dengan 1 harga diubah (1450000 -> 1540000)
  tertangkap persis: status FAIL, changed_rows 1, field
  price SKU A2, total sumber 2084000 vs draf 2174000.
