# Skill: Server VPN Sendiri — Amnezia / wg-easy

Tujuan: Hermes membantu pemilik menyiapkan, memasang, memeriksa, dan
merawat server VPN pribadi tanpa mengarang bahwa repo saja sudah
menjadi VPN aktif. VPN tetap membutuhkan server/VPS dengan IPv4
publik yang selalu menyala. Hermes adalah pengelola rencana dan
checklist; server VPN berjalan di VPS pemilik, bukan di repo Hermes.

## Repo acuan yang sudah di-clone lokal

Clone dangkal dibuat 31 Desember 2026 di workspace pemilik, belum
dijalankan:

- `amnezia-vpn/amnezia-client` — aplikasi Amnezia VPN untuk
  memasang dan mengelola VPN di server sendiri.
  Commit acuan: `c7323d9d82d125aeb1be4148442c32562618ce9e`.
- `wg-easy/wg-easy` — server WireGuard dengan panel web.
  Commit acuan: `4141629ffc99b9c6182e95b99fec7f9a0eba0ab4`.

Kode asing dibaca dan diaudit dulu sebelum dijalankan. Jangan
memasukkan seluruh repo asing ke Hermes; simpan tautan, commit,
keputusan, dan checklist yang relevan saja.

## Dua jalan

1. **Gratis: Oracle Cloud Always Free + wg-easy**
   - Server gratis yang umum dipakai adalah ARM, jadi gunakan
     wg-easy/WireGuard, bukan Amnezia.
   - Pendaftaran biasanya membutuhkan kartu untuk verifikasi;
     kapasitas gratis dapat habis dan server idle dapat ditarik.
   - Cocok bila pemilik memang punya kartu yang diterima dan
     sabar menunggu kapasitas.
2. **Paling sederhana: VPS Singapura x86-64 + Amnezia**
   - Lokasi Singapura dekat Indonesia untuk latensi rendah.
   - Contoh harga yang dicek 31 Desember 2026 sekitar US$5/bulan
     untuk VPS 1 GB RAM, sebelum pajak dan kurs. Cek ulang harga
     resmi sebelum membeli.
   - Aplikasi Amnezia memasang komponen server melalui SSH.

## Syarat Amnezia

- Virtualisasi KVM, bukan OpenVZ/LXC.
- CPU x86-64, minimal 1 core.
- RAM minimal 1 GB; 2 GB dan 2 vCPU untuk 10+ koneksi.
- SSD minimal 10 GB.
- IPv4 publik; IPv6-only tidak cukup.
- Ubuntu 22.04/24.04 atau Debian 12/13.
- Akses SSH root atau sudo tanpa prompt password.

## Alur kerja Hermes

1. Tanyakan tujuan dan lokasi: kecepatan dari Indonesia biasanya
   Singapura; negara lain hanya bila memang dibutuhkan.
2. Tanyakan jalan server: Oracle gratis, sewa VPS, atau VPS yang
   sudah dimiliki. Jangan membeli/mendaftar tanpa persetujuan dan
   pembayaran pemilik.
3. Verifikasi spesifikasi sebelum pemasangan: KVM, arsitektur,
   RAM, IPv4 publik, sistem operasi, dan kuota bandwidth.
4. Pemilik memasukkan password/private key server sendiri di
   aplikasi resmi. Rahasia tidak dikirim ke chat dan tidak masuk
   repo publik.
5. Pasang satu protokol dulu. Buat konfigurasi terpisah untuk
   tiap perangkat agar satu perangkat dapat dicabut tanpa
   mengganggu perangkat lain.
6. Uji hasil: alamat IP berubah ke server, DNS tidak bocor,
   koneksi stabil, kecepatan cukup, dan aplikasi penting tetap
   dapat dibuka.
7. Kunci server: SSH key, pembaruan sistem, firewall seperlunya,
   panel admin tidak dibuka bebas, cadangan konfigurasi disimpan
   privat oleh pemilik.
8. Catat hanya status non-rahasia: penyedia, negara, tanggal
   pasang, protokol, jumlah perangkat, dan tanggal perawatan.

## Batas dan larangan

- Jangan menjanjikan VPN membuat pengguna anonim sepenuhnya.
  Penyedia VPS tetap dapat melihat metadata server, dan situs
  tetap mengenali akun yang login.
- Jangan memakai server publik gratis tak dikenal untuk bank,
  email utama, atau akun penting.
- Jangan membagikan konfigurasi VPN, private key, password SSH,
  atau token ke grup/repo publik.
- Jangan menjual akses VPN tanpa memahami aturan penyedia,
  penyalahgunaan, pembayaran, dan tanggung jawab hukum pemilik
  server.
- Bila server belum ada, statusnya "rencana siap", bukan "VPN
  aktif".

## Langkah pertama pemilik

Pilih satu: coba Oracle gratis dengan kartu sendiri, sewa VPS
Singapura sekitar US$5/bulan, atau gunakan VPS yang sudah dimiliki.
Setelah server tersedia, Hermes memandu pemeriksaan spesifikasi dan
pemasangan satu perangkat dulu sebelum menambah perangkat lain.
