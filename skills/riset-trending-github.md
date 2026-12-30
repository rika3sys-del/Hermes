# Skill: riset-trending-github

Metadata:
- Tema: daftar repo GitHub Trending harian (metadata saja)
- Dipakai saat: cek repo yang naik hari ini, atau bahan riset alat
  gratis sebelum masuk laporan
- Pasangan: `skills/riset-dork-aman.md`, `skills/keamanan.md`

## Tujuan
Mencatat repo publik yang sedang naik di GitHub Trending hari ini
(nama repo, deskripsi, bahasa, bintang hari ini) ke laporan
bertanggal, tanpa mengambil atau menjalankan kode repo asing.

## Cara jalan
Dari folder repo:
```bash
python hermes/main.py trending
```
Atau langsung:
```bash
python hermes/trending.py
```
Script `hermes/trending.py` memakai stdlib Python saja (tanpa
dependency eksternal, tanpa API key). Sumber utama: HTML publik
`https://github.com/trending`; kalau jaringan gagal, jatuh ke daftar
statis offline 31 Des 2026 dan laporan menandai sumbernya "statis".
Hasil ditulis ke `laporan/trending-github-YYYY-MM-DD.md`.

## Aturan
- Hanya metadata: nama, deskripsi, bahasa, bintang hari ini.
  Jangan menyalin kode, README, atau isi repo trending.
- Kode repo asing hanya dicatat/dibaca lalu diaudit dulu
  (`skills/keamanan.md`); tidak pernah dijalankan otomatis dari
  script ini, terutama alat hacking/otomasi berisiko (mis.
  Decepticon, agent-wechat, atau anti-detect browser).
- Bintang banyak bukan bukti aman atau bermanfaat. Jangan klaim
  lebih dari yang tampil di halaman trending; deskripsi kosong
  ditulis "-", angka yang tidak terbaca jangan dikarang.
- Kalau laporan bersumber "statis", sebut tanggal daftarnya —
  jangan seolah-olah hasil live hari ini.
- Tidak ada token/API key yang disimpan di repo; script ini tidak
  butuh kredensial apa pun.

## Format laporan
Tabel: `Repo | Deskripsi | Bahasa | Bintang hari ini`, satu baris
per repo, plus baris sumber dan waktu pengambilan.
