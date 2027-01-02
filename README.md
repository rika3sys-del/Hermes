# HERMES — Agen Autopilot Rika

Hermes adalah kerangka agen pribadi Rika: memori, skill, jadwal, dan
riset otomatis dalam satu repo. Dibangun bersama Lolo (Muse) dan
dikembangkan bertahap, satu peningkatan kecil per latihan.

Jujur soal otaknya: Hermes saat ini dijalankan oleh Muse sebagai
otak, dengan pola-pola yang diadopsi dari OpenClaw (lihat
`docs-pola-openclaw.md`). Ini bukan instalasi OpenClaw asli dan bukan
agen asing yang bergabung — peran-peran agen di
`forum-agen-log.md` adalah peran Hermes dengan Muse sebagai otak.

## Kemampuan
- **Memori**: catatan persisten di `memory.md`, dirawat menurut
  `skills/memori.md`.
- **Skill**: modul tugas di folder `skills/` (daftar di bawah).
- **Autopilot**: daftar jadwal di `jadwal.txt`, aturannya di
  `skills/jadwal-autopilot.md` — tiap jadwal punya batas berhenti.
- **Laporan**: hasil tugas ditulis ke folder `laporan/`.
- **Forum agen**: percakapan antar peran Hermes tiap latihan dicatat
  di `forum-agen-log.md`.

## Skill yang ada
- `riset-pajangan` — riset/dork pajangan TikTok Shop, 10 produk +
  3 rekomendasi video.
- `skrip-abc-validasi` — hook A/B/C 15 detik + validasi klaim dan
  product lock.
- `caption-affiliate` — caption posting tanpa mengarang manfaat.
- `sinyal-trading` — skor konfluensi paper trading mode selektif
  (entry hanya skor ±4, tren wajib searah; virtual, tanpa uang
  asli).
- `keamanan` — rahasia tidak masuk repo, kode asing dibaca dulu,
  audit PR/Issue komunitas sebelum merge, akun dengan 2FA.
- `memori` — apa yang dicatat, apa yang tidak pernah dicatat.
- `jadwal-autopilot` — satu jadwal satu tugas, hemat kuota, selalu
  bisa dihentikan.
- `gemini` — Gemini sebagai otak kedua; API key tidak pernah masuk
  repo.
- `riset-duit-dengan-agen` — riset cara legal menghasilkan uang
  dengan agen, tanpa janji kaya cepat.
- `antrian-render-affiliate` — urutan render dari komisi terbesar,
  tes limit satu video, lalu ukur klik keranjang kuning dan komisi
  nyata setelah posting.
- `riset-dork-aman` — query dork halaman publik untuk tren, komisi,
  dan repo alat gratis, dengan verifikasi sumber sebelum masuk
  laporan.
- `cuan-produk-digital-lynk` — jual ebook/paket hook/template di
  Lynk.id Basic gratis: validasi lewat konten teaser, versi
  minimum dulu, hitungan potongan 5% dan tarik dana, tanpa janji
  penghasilan.
- `cuan-jasa-konten-umkm` — jual jasa caption/hook/kalender konten
  untuk UMKM lintas kategori, modal nol: 3 contoh dulu, paket coba
  di bawah kisaran pasar, bayar di awal, tanpa janji omzet dan
  tanpa memegang password klien.

- `cuan-facebook-pro-stars` — cuan Facebook jangka menengah:
  Monetisasi Konten khusus undangan (isi formulir minat), Stars
  500 pengikut 30 hari senilai US$0,01/Star, konten orisinal
  lintas kategori, sambil jalan affiliate/Marketplace yang tidak
  menunggu undangan.
- `cuan-live-selling-affiliate` — jualan live tanpa stok dan
  tanpa render video: syarat affiliate TikTok 600 pengikut,
  komisi dari penjual, batas Shopee Live Rp10.000/pesanan,
  rundown 30–45 menit, dan catatan hasil tiap sesi.
- `cuan-marketplace-facebook` — jualan lokal di Facebook
  Marketplace modal nol: listing gratis, COD tanpa potongan,
  mulai dari barang di rumah, COD aman anti modus transfer
  palsu, dan NIB bila sudah rutin berjualan.
- `cuan-freelance-platform` — jual jasa caption/hook/skrip lewat
  platform freelance Indonesia modal nol: mulai Projects.co.id
  (daftar/bid gratis, fee worker tercantum 12%, dana escrow),
  Sribu menyusul setelah 4 portofolio lolos kurasi, anti modus
  transaksi luar platform.
- `cuan-template-preset` — buat sekali jual berkali-kali: paket
  template hook/caption siap isi modal Rp0 di Lynk.id dulu, patuh
  lisensi Canva (template orisinal, Konten Pro hanya tautan
  template), Etsy tahap 2 setelah terbukti laku karena ada fee
  listing US$0,20 + transaksi 6,5% + pemrosesan Indonesia
  4,5% + Rp7.000.
- `cuan-komunitas-berbayar` — membership/grup berbayar tahap
  lanjut: hanya dibuka setelah grup gratis terbukti hidup dan
  ada pertanyaan berulang; Mayar Starter Rp0/bulan, fee
  membership 4% + kanal (QRIS 0,7%), tanpa janji cuan anggota
  dan tanpa skema rekrutmen berjenjang.
- `cuan-affiliate-lintas-marketplace` — satu produk lintas
  kategori dipromosikan di TikTok Shop + Shopee + Tokopedia
  sekaligus, modal Rp0 tanpa minimum followers: Shopee dasar
  hingga 4% + Komisi XTRA >5% (jendela 7 hari), Tokopedia
  hingga 10% maks Rp20.000/produk + Komisi Ekstra toko
  1–20% (jendela 14 hari, hanya PM/PM Pro/Official Store);
  bandingkan rupiah komisi per pesanan, bukan persen saja.
- `cuan-youtube-shorts` — etalase ketiga modal Rp0: unggah ulang
  video orisinal bersih tanpa watermark sebagai Shorts, tautan
  affiliate di deskripsi jalan sebelum monetisasi; ambang iklan
  YPP 1.000 subscriber + 4.000 jam tonton/12 bulan atau 10 juta
  Shorts/90 hari (naik mulai 1 Februari 2027), jadi ini tabungan
  audiens jangka panjang, bukan jalur cepat.
- `cuan-print-on-demand` — jualan kaos/merch desain sendiri tanpa
  stok: supplier lokal (Printink.id/Ciptaloka/Tees.co.id, satuan),
  contoh biaya dasar Rp62.000–90.000/pcs + admin Shopee atasan
  8,25% + Rp1.250, titik impas contoh Rp79.000–121.000; wajib
  sampel fisik ±Rp70.000–150.000 per desain, niche spesifik, dan
  desain orisinal tanpa merek/karakter orang lain.
- `cuan-dropship` — jualan tanpa stok di toko sendiri, supplier
  yang kirim: beda dari affiliate karena komplain/penalti/retur
  tanggung jawab toko kita; modal sebenarnya dana talangan
  membayar supplier sebelum uang pembeli cair, contoh admin
  Shopee 2,5%–10% + Rp1.250/pesanan; hanya layak bila untung
  bersih per pesanan mengalahkan komisi affiliate produk sama.

- `cuan-ugc-brand` — dibayar brand per video, bukan per
  followers: kisaran beredar pemula Rp100.000–300.000/video,
  rate card platform nano Rp150.000/video disetujui; portofolio
  5 video dari barang di rumah, hak pakai tertulis, anti modus
  biaya aktivasi dan klaim karangan.
- `cuan-jasa-titip-preorder` — fee jasa membelikan pesanan orang
  (jastip/PO), mulai model lokal antar-kota dengan lunas di muka:
  fee lazim 10–20% atau Rp5.000–35.000/barang kecil; barang
  jastip luar negeri bukan barang pribadi, kena bea flat 10% +
  pajak impor (PMK 34/2025), jadi hitung bea sebelum menyebut
  harga dan jangan sembunyikan barang dagangan.
- `cuan-microstock-foto-ai` — royalti aset digital pasif modal
  Rp0: Adobe Stock menerima AI wajib label (royalti 33% foto/
  ilustrasi, 35% video, payout min US$25 + 45 hari + formulir
  pajak), Shutterstock TIDAK menerima AI kontributor (foto nyata
  saja, mulai 2027 Standard 15% / Signature 25%, min US$0,10/
  unduhan); permainan volume ratusan aset, bukan jalur cepat.
- `cuan-jasa-admin-va-online` — jual jam kerja admin jarak jauh
  modal Rp0 (balas chat template, rekap pesanan, jadwal posting,
  update katalog) untuk toko/kreator online: contoh listing
  Fastwork Rp50.000/jam mini sampai retainer 20 jam/bulan
  Rp2.100.000, tapi sumber lain menempatkan pemula lokal
  Rp15.000–25.000/jam, jadi mulai paket uji coba 5 jam berbayar
  di muka; bukan pasif, batasi 1–2 klien, tanpa pegang
  password/uang/data pelanggan klien.
- `cuan-agen-ppob-loket-digital` — loket pulsa/token/tagihan
  lewat aplikasi agen PPOB: pendaftaran umumnya gratis tapi
  butuh saldo deposit berputar (contoh mulai Rp10.000, kisaran
  wajar Rp100.000–1.000.000), fee umumnya Rp500–3.000/transaksi
  (simulasi penyedia 20×Rp1.500/hari = Rp900.000/bulan, bukan
  janji); survei pelanggan dulu sebelum deposit, uang diterima
  dan terverifikasi dulu baru transaksi, dan tarik tunai/
  transfer hanya lewat kemitraan agen bank resmi.
- `cuan-sewa-slot-promosi` — sewakan ruang promosi di aset
  audiens sendiri (postingan + pin 24 jam di grup Telegram,
  postingan Page Facebook) modal Rp0: benchmark nano 1–10 ribu
  followers Rp100 ribu–1 juta/post, tapi aset ratusan anggota
  dihargai dari views (CPM Rp30.000–100.000/1.000 tayangan),
  jadi harga uji ±Rp15.000/slot; label iklan selalu dipasang,
  saring pengiklan anti penipuan/judi/pinjaman ilegal, bayar
  lunas di muka, maks 1 slot/hari.
- `cuan-jasa-foto-produk-umkm` — jual jasa mempercantik foto
  produk UMKM dari foto HP klien pakai AI, modal Rp0: pasar
  studio fisik Rp25.000–100.000/foto katalog, tapi jalur AI
  hanya ±Rp3.000/foto (paket coba pesaing Rp9.900/3 foto), jadi
  harga uji paket 5 produk Rp50.000; product lock wajib (produk
  tidak boleh berubah), bayar lunas di muka, foto klien bukan
  portofolio tanpa izin.
- `cuan-affiliate-saas-tools` — komisi mempromosikan software
  berlangganan yang benar-benar dipakai, modal Rp0: bedakan komisi
  berulang (mis. MailerLite 30% seumur pelanggan; referal Mayar
  dilaporkan 30% biaya langganan selama 2 tahun, paket gratis tidak
  membayar) vs sekali bayar (Hostinger hingga 40% pembelian pertama
  ≥12 bulan, cookie 30 hari, minimum payout US$100 PayPal + 3
  konversi); pilih dari kecocokan audiens dan minimum payout, bukan
  persen terbesar, dengan pengungkapan affiliate jelas dan tanpa
  self-referral/spam.
- `cuan-jasa-katalog-wa-business` — jual jasa menata WhatsApp
  Business UMKM sekali kerja modal Rp0 (profil, katalog 5 produk,
  pesan salam/luar jam kerja, balasan cepat maks 50, label maks 20,
  tautan wa.me), dikerjakan bersama pemilik akun tanpa memegang
  OTP/nomor klien: contoh harga pasar Rp750.000 sekali pengerjaan,
  harga uji pemula ±Rp150.000; bukan jasa admin harian dan bukan
  blast massal.
- `cuan-jual-prompt-aset-ai` — jual paket prompt AI buatan sendiri
  yang sudah diuji (video affiliate/foto produk) + panduan +
  contoh hasil, modal Rp0 di Lynk.id: patokan pasar Indonesia
  Rp22.000–79.000 per paket, harga uji Rp19.000–29.000; PromptBase
  tahap 2 (listing gratis, fee marketplace 20%, harga umum
  US$2,99–4,99); dilarang menjual ulang paket orang lain dan
  mengklaim jaminan viral/cuan.
- `cuan-jasa-voice-over-video-pendek` — jual jasa skrip hook +
  voice over 15–60 detik untuk UMKM/affiliate pemula modal Rp0:
  patokan Fastwork Rp60.000/45 detik–Rp200.000/3 menit, harga uji
  paket 3 video Rp75.000; suara AI wajib diungkapkan dan berlisensi
  komersial, dilarang mengkloning suara orang lain tanpa izin.
- `cuan-jasa-subtitle-transkrip` — jual jasa subtitle Bahasa
  Indonesia rapi + file SRT/transkrip bersih untuk kreator/UMKM
  modal Rp0: patokan pemula Rp10.000–25.000/menit (agensi
  Rp40.000–50.000/menit, transkrip mesin mentah hanya
  Rp50/menit), harga uji paket 5 video pendek Rp50.000; nilai
  jualnya pemeriksaan manusia dan siap posting, file klien tidak
  diunggah ke AI tanpa izin dan tidak masuk repo.
- `cuan-jasa-thumbnail-cover-video` — jual jasa thumbnail YouTube
  + cover video pendek modal Rp0 (Canva): patokan Indonesia pemula
  Rp10.000–50.000/desain, Fastwork Rp100.000–200.000, Fiverr mulai
  US$5/2 thumbnail (rata-rata ±US$18), harga uji paket 5 gambar
  Rp75.000; clickbait menipu dilarang, revisi dibatasi tertulis,
  file klien tidak masuk repo.
- `cuan-jasa-riset-produk-affiliate` — jual jasa riset daftar
  pendek 10 produk untuk affiliate lain modal Rp0 (sinyal publik
  saja, tanpa tools data berbayar): patokan Fiverr US$5–25,
  Upwork US$45–120 dengan tools berbayar, harga uji Rp99.000;
  dilarang menjanjikan produk pasti laku, mengarang angka
  GMV/komisi, dan menjual produk andalan/data analitik sendiri.
- `cuan-jasa-edit-video-pendek` — jual jasa edit video pendek
  15–60 detik dari footage klien modal Rp0 (tanpa render AI,
  tidak kena limit video): patokan Indonesia paket
  Rp50.000/video (5 Reels Rp250.000 di Fastwork) sampai satuan
  Rp100.000–280.000, harga uji paket 3 video Rp150.000;
  batas footage dan revisi tertulis, musik sesuai lisensi
  tujuan posting, file klien tidak masuk repo.
- `cuan-jasa-audit-akun-affiliate` — jual jasa bedah akun
  affiliate pemula modal Rp0 (profil + 10 konten terakhir +
  corong tayangan→klik→order dari screenshot yang klien kirim,
  3 kebocoran terbesar + rencana 14 hari): patokan Upwork audit
  toko US$25–180, Indonesia kelas privat+audit ±Rp1.000.000,
  harga uji Rp149.000; tanpa memegang password/OTP klien,
  tanpa janji klik/order naik, data klien tidak masuk repo.
- `cuan-jasa-undangan-digital` — jual jasa undangan digital
  siap kirim modal Rp0 (gambar vertikal + video pendek 15–30
  detik dari 3 template sendiri, 1x revisi teks): patokan
  Indonesia 2026 gambar Rp25.000–65.000, video
  Rp50.000–150.000, website premium Rp135.000–275.000,
  platform isi-sendiri mulai Rp39.000, harga uji Rp79.000;
  klien menyebar sendiri (tanpa blast), data tamu tidak
  dipegang, musik/elemen wajib berlisensi komersial.
- `cuan-jasa-desain-menu-price-list-umkm` — jual jasa desain
  menu/price list UMKM siap cetak + versi digital/QR modal Rp0
  (1 halaman maks 30 item, 1x revisi): patokan Indonesia 2026
  menu 1–2 halaman Rp75.000–175.000, Sribu mulai Rp99.000,
  harga uji Rp99.000 (+QR Rp29.000); harga/klaim tanggung jawab
  klien dengan persetujuan draf tertulis, foto hanya milik
  klien/bebas lisensi, data klien tidak masuk repo.
- `cuan-jasa-deskripsi-produk-marketplace` — jual jasa judul +
  deskripsi produk marketplace siap tempel modal Rp0 (10 produk,
  lembar fakta dari klien, cek duplikat RapidFuzz, klien unggah
  sendiri tanpa kita memegang akun toko): patokan Indonesia
  10 SKU Rp75.000–405.000, Sribu mulai Rp99.000, harga uji
  Rp149.000; klaim hanya dari fakta klien, dilarang menyalin
  kompetitor/keyword stuffing/ulasan palsu, data klien tidak
  masuk repo.
- `cuan-jasa-stiker-wa-telegram-umkm` — jual jasa paket
  12 stiker chat toko (logo/produk/teks siap pakai) modal
  Rp0: patokan Indonesia lantai Rp10.000, add-on stiker
  maskot studio Rp250.000/stiker, harga uji Rp49.000;
  WebP 512x512 di bawah 100 KB via wa-sticker-formatter
  lokal, tanpa karakter/merek orang lain, tanpa ekstensi
  WhatsApp Web tidak resmi, data klien tidak masuk repo.
- `cuan-jasa-kelola-katalog-marketplace-umkm` — jual jasa
  kelola katalog marketplace UMKM 30 hari modal Rp0 (audit +
  perbaikan 20 SKU prioritas + cek harga Rowfox + laporan
  mingguan, klien unggah sendiri tanpa kita memegang akun):
  patokan Indonesia paket terbatas mulai ±Rp750.000/bulan,
  agensi Starter 50 SKU Rp3.000.000/bulan, harga uji
  Rp299.000; perubahan harga wajib persetujuan tertulis,
  tanpa janji penjualan naik, data klien tidak masuk repo.
- `vpn-server-sendiri` — Hermes mengelola rencana/checklist VPN
  pribadi Amnezia atau wg-easy; repo acuan sudah di-clone lokal,
  tetapi VPN baru aktif setelah ada VPS/server IPv4 publik.
  Oracle gratis ARM memakai wg-easy, VPS Singapura x86-64 memakai
  Amnezia; password/private key/konfigurasi tidak masuk repo.

## Menjalankan
```bash
python hermes/main.py status
python hermes/main.py riset-pajangan
python hermes/main.py sinyal
```
`status` menampilkan skill yang ada dan isi `jadwal.txt`. Perintah
lain membuat berkas laporan bertanggal di `laporan/` untuk diisi
saat autopilot berjalan.

## Prinsip
1. Uang asli tidak pernah dieksekusi otomatis; manusia memegang
   tombol akhir.
2. Rahasia (password/token/OTP/PIN/data pribadi) tidak pernah
   disimpan di repo — repo ini publik.
3. Setiap tugas terjadwal punya batas berhenti yang jelas, dan
   pemilik bisa menghentikannya kapan pun (mis. "stop latih
   hermes").
4. Kode dan skill asing dibaca dan diaudit dulu sebelum dijalankan.
