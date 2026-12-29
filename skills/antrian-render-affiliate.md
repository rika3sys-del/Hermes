# Skill: antrian-render-affiliate

Metadata:
- Tema: affiliate pajangan/dekorasi TikTok Shop Indonesia
- Dipakai saat: brief/foto produk sudah siap tapi render video
  terbatas, atau video selesai dan hasilnya perlu diukur
- Pasangan: `skills/riset-pajangan.md`,
  `skills/skrip-abc-validasi.md`, `skills/caption-affiliate.md`

## Tujuan
Mengubah stok brief menjadi video yang benar-benar terposting dan
terukur, tanpa menumpuk riset baru saat antrian lama belum jalan.
Urutan kerja diukur dari hasil nyata — video terposting, klik
keranjang kuning, komisi — bukan dari jumlah laporan.

## Aturan antrian
1. Satu produk = satu baris antrian: nama, komisi per penjualan bila
   tahu, brief siap/tidak, foto referensi siap/tidak, status
   (antri / render gagal-limit / terposting), dan varian hook A/B/C.
2. Urutan render: komisi per penjualan terbesar dulu, kecuali ada
   alasan musim/tren yang dicatat. Produk tanpa brief atau foto
   tidak masuk antrian render.
3. Render hanya dipicu permintaan langsung pemilik (mis. kata
   "render"), bukan jadwal otomatis — supaya kuota tidak terbakar
   percobaan yang pasti ditolak limit.
4. Satu video pertama dipakai sebagai tes limit. Bila ditolak,
   berhenti, catat tanggal/jam dan pesan penolakannya, jangan
   mengulang berkali-kali di hari yang sama.
5. Bila tes berhasil, lanjutkan antrian sesuai urutan pada sesi
   yang sama selama kuota masih mengizinkan.

## Ukur hasil setelah posting
Catat per video, 24 jam dan 7 hari setelah posting:
- tayangan, klik keranjang kuning, penjualan, komisi (angka dari
  dasbor pemilik; jangan mengarang bila belum terlihat);
- varian hook yang dipakai dan jam posting.
Keputusan berikutnya dari angka itu:
- klik bagus tapi belum ada penjualan: buat varian hook lain untuk
  produk yang sama sebelum pindah produk;
- klik kecil setelah dua varian: turunkan prioritas produknya;
- komisi nyata masuk: produk sejenis naik prioritas di riset
  pajangan berikutnya.

## Aturan jujur
- Video yang belum terposting tidak dihitung sebagai hasil, dan
  klik/komisi tidak boleh dijanjikan sebelum ada angkanya.
- Alternatif gratis (mis. reel dari foto) hanya dipakai bila
  pemilik menilai kualitasnya cukup; jangan menyebutnya setara
  format video utama bila memang berbeda.
- Tidak ada rahasia, token, atau data pribadi di catatan antrian;
  repo Hermes publik.

## Format tabel antrian
| Urutan | Produk | Komisi/sale | Brief | Foto | Status | Hook |
|---|---|---|---|---|---|---|
Lalu tabel hasil: | Produk | Posting | Tayangan | Klik keranjang |
Penjualan | Komisi |
