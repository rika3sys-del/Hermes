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
