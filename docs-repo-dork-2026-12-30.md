# Katalog Repo Dork Bagus — 30 Desember 2026

Pilihan terbaik dari dork repo hari ini untuk Hermes. Ini katalog/pola untuk diaudit dulu sebelum dipakai — bukan instalasi, bukan menjalankan kode asing mentah-mentah.
Prinsip: gratis dulu, buktikan hasil, baru bicara bayar. Token/API key/cookie tidak pernah masuk chat atau repo publik ini.

## 1. Vanszs/Tiktok-Agentic-Video
- Tautan: https://github.com/Vanszs/Tiktok-Agentic-Video (57★)
- Kegunaan: Sistem 8 agen khusus TikTok Shop Affiliate Indonesia — riset produk, strategi hook/durasi 15 detik, skrip A/B/C Bahasa Indonesia, validasi, publish. Paling mirip alur MASTER-V11 Rika; pola perannya bisa diserap Hermes.
- Biaya: Gratis MIT, mode dry-run offline tanpa API key; mode live butuh API video/voice berbayar (Seedance ±$0,05/detik menurut README).
- Risiko: Biaya API live; audit kode dulu sebelum jalan.

## 2. bismillah123-jp/gflow-affiliate
- Tautan: https://github.com/bismillah123-jp/gflow-affiliate (0★, 1 fork, lisensi MIT, terakhir aktif 4 Okt 2026)
- Kegunaan: Pipeline video affiliate 9:16 via Google Flow: riset → gambar katalog → storyboard 3 scene → video 10 detik → VO Indonesia (edge-tts gratis) → final.mp4. Sudah dibedah (baca kode saja) dan dry-run-nya jalan; foto produk sendiri bisa dipakai sebagai referensi.
- Biaya: Kode gratis, tidak ada API berbayar; generate memakan kredit Google Flow akun sendiri (1 video = 1 HD + 3 storyboard + 1 video, lebih boros dari 1 klip manual).
- Risiko (catatan audit): Login Google cara DIRECT saja. JANGAN import cookies, JANGAN VNC tunnel publik (trycloudflare) — dua cara itu yang disarankan repo dan dua-duanya berisiko. Otomasi Flow via gflow-cli/Playwright bukan resmi Google, ada risiko ToS/akun dibatasi; pakai akun yang siap menanggung risiko. Durasi 10 detik bukan 15, VO TTS, product-lock best-effort, gaya POV tangan di bawah MASTER-V11. Hasil generatif wajib ditonton sebelum posting.

## 3. revin212/automated-affiliate
- Tautan: https://github.com/revin212/automated-affiliate
- Kegunaan: Sistem Shopee Affiliate Indonesia: carousel + caption Gemini, approval lewat bot Telegram, posting Threads & Facebook Page via Meta Graph API, katalog bio. Relevan buat jalur Facebook + Shopee Rika.
- Biaya: Gratis diunduh; butuh Gemini API key (ada tier gratis) + token Telegram/Meta.
- Risiko: Mode scraper Shopee bisa melanggar ToS — pakai API resmi/manual saja.

## 4. FujiwaraChoki/MoneyPrinterV2
- Tautan: https://github.com/FujiwaraChoki/MoneyPrinterV2
- Kegunaan: Bikin Shorts/Reels dari topik: skrip, gambar, VO (Edge TTS banyak bahasa), caption, potong video. Bahan konten Facebook tanpa limit render.
- Biaya: Self-host gratis (AGPL); versi browser $29/bulan jangan diambil.
- Risiko: Stok generik, bukan product-lock; cek fakta skrip sebelum posting.

## 5. couperai/couper-poster
- Tautan: https://github.com/couperai/couper-poster
- Kegunaan: Autopilot sosmed self-host: jadwal Reels/Shorts Facebook, Instagram, YouTube, Threads, Telegram; statistik hook/retention; auto-reply komentar; REST API + MCP buat agen.
- Biaya: Gratis MIT; pakai app Meta/Google sendiri.
- Risiko: Setup token Meta; posting otomatis tetap harus gaya manusia dan patuh kebijakan platform.

## 6. ScrapeCreators/social-media-research-skills
- Tautan: https://github.com/ScrapeCreators/social-media-research-skills (10.364★)
- Kegunaan: Skill agen AI riset media sosial — postingan outlier, mining komentar, bedah kompetitor, ad library, tren TikTok/Instagram/YouTube. Polanya bisa ditiru buat cari hook yang lagi meledak.
- Biaya: Repo gratis diunduh; layanan ScrapeCreators di belakangnya mungkin berbayar/kuota — cek dulu, jangan bayar tanpa bukti hasil.
- Risiko: Ketergantungan layanan berbayar; hanya data publik.

## 7. heygen-com/hyperframes
- Tautan: https://github.com/heygen-com/hyperframes (116.215★)
- Kegunaan: Editor video AI open-source: tulis HTML, render jadi MP4 — jalur render lokal gratis yang patut diuji buat video produk.
- Biaya: Gratis, open-source (menurut deskripsi repo).
- Risiko: Tanpa janji setara MASTER-V11; uji kualitas dulu sebelum produksi.

## 8. nsiregar/shpee
- Tautan: https://github.com/nsiregar/shpee (8★)
- Kegunaan: Wrapper Python untuk API resmi Shopee Affiliate — jalur resmi ambil data produk/penawaran buat bahan postingan Facebook/Shopee dan mirroring Shopee Video.
- Biaya: Gratis diunduh; akses API resmi mengikuti ketentuan Shopee.
- Risiko: Kredensial API dipegang pemilik sendiri, jangan di chat/repo.

## 9. lowtidebuild/ebook-writer
- Tautan: https://github.com/lowtidebuild/ebook-writer
- Kegunaan: Multi-agen topik → ebook PDF siap cetak (riset-tulis-edit-ilustrasi-typeset). Bahan produk digital Lynk.id.
- Biaya: Gratis Apache-2.0; gambar Gemini/OpenAI bisa berbayar.
- Risiko: Kualitas isi wajib dicek manusia sebelum dijual.

## 10. EzkielynaGroup/bot-wa-ai-starter
- Tautan: https://github.com/EzkielynaGroup/bot-wa-ai-starter
- Kegunaan: Starter bot CS AI Bahasa Indonesia untuk Telegram + WhatsApp Cloud API resmi, info toko di satu file, batas harian anti boros. Bahan jasa AI untuk UMKM.
- Biaya: Gratis MIT; biaya token AI + tarif WhatsApp Cloud API Meta.
- Risiko: Jangan pakai Baileys/whatsapp-web.js (melanggar ketentuan, nomor bisa diblokir); jalur resmi saja.

## Catatan pakai
- Urutan coba: nomor 1–2 untuk video affiliate, 3+8 untuk Shopee/Facebook, sisanya sesuai jalur cuan yang dipilih.
- Semua diaudit sebelum jalan, mode gratis/dry-run dulu, scraping hanya data publik seperlunya dan hormati ToS/robots.
- Jalur resmi (API affiliate, Graph API, WhatsApp Cloud API) selalu didahulukan.
