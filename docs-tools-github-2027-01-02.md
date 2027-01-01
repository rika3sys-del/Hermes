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
