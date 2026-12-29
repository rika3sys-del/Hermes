# Skill: sinyal-trading

Metadata:
- Tema: sinyal trading paper (virtual, tanpa uang asli)
- Dipakai saat: pantau paper trade tiap 15 menit, menilai kandidat entry
- Pasangan: `jadwal.txt` (pantau-paper-trade), `memory.md`

## Tujuan
Menilai peluang LONG/SHORT secara disiplin untuk belajar trading,
bukan mengejar entry. Sinyal yang lemah lebih baik dilewatkan
daripada memaksa posisi.

## Skor konfluensi (-5 sampai +5)
Nilai tiap kandidat dari gabungan faktor, bukan satu indikator:
1. Tren dan struktur harga (arah timeframe besar vs kecil).
2. Momentum dan volume (menguat atau melemah).
3. Level penting: support/resistance dan jarak ke level itu.
4. Sentimen dan berita terbaru yang relevan (just-in news).
5. Aktivitas whale / arus besar bila datanya tersedia.
Filter anti-pump: kenaikan sangat cepat tanpa dasar diturunkan
skornya, bukan dikejar.

## Ambang keputusan (mode selektif)
- Skor >= +4: kandidat LONG paper.
- Skor <= -4: kandidat SHORT paper.
- Skor +2/+3 atau -2/-3: belum entry. Laporkan sebagai sinyal
  belajar: koin, condong LONG/SHORT, skor, harga, faktor
  terkuat, dan apa yang kurang untuk entry. Jangan ulangi
  koin + skor yang sama kecuali koin berubah atau skor
  berubah >= 1 poin.
- Skor -1 sampai +1: tidak ada sinyal, diam saja.

Syarat wajib sebelum entry, walau skor sudah cukup:
- Tren dan struktur harga harus searah dengan posisi; skor
  tinggi dari faktor lain tidak menambal tren yang melawan.
- Harga tidak sedang di tengah range (mid-range): entry hanya
  dekat level yang jelas, supaya stop loss punya dasar.
- Maksimal 2 posisi searah dan 4 posisi total dalam satu waktu.

## Aturan risiko (rem)
- Paper/virtual saja; tidak ada order uang asli dari skill ini.
  Keputusan uang asli selalu di tangan manusia.
- Stop loss mengikuti volatilitas, take profit rasio 1:2.
- Ukuran posisi dari risiko tetap per trade (patokan 1% saldo),
  bukan dari rasa yakin.
- Leverage dibatasi menurut kelas koin: BTC/ETH maksimal 4x,
  koin likuid besar 3x, koin volatil/meme 2x.
- Setelah stop loss, jeda (cooldown) 30 menit sebelum entry
  baru; stop-loss beruntun bukan alasan balas dendam entry.
- Ada batas berhenti keseluruhan (target, batas rugi, jumlah
  putaran, tanggal akhir) yang disepakati sebelum mulai.

## Format laporan
Entry dan penutupan selalu menyebut jumlah koin, bukan hanya
margin dan leverage:
`LONG <koin> <jumlah> koin @ <harga>, skor <+x>, SL <harga>, TP <harga>`
Penutupan menyebut hasil take profit / stop loss secara utuh
(ditulis lengkap dulu, singkatan belakangan) dan saldo virtual
terbaru.

## Jurnal
Catat tiap posisi tertutup. Tinjau berkala (mis. tiap 10 posisi,
dan tinjauan dalam tiap 30 posisi tertutup): win rate, faktor
yang paling sering benar/salah, dan satu perbaikan aturan —
bukan mengubah semua aturan sekaligus. Dengan take profit 1:2,
win rate impas (breakeven) sekitar 34%: di bawah itu strategi
belum terbukti, sebagus apa pun cerita satu posisi.

Mode selektif ini tidak menjamin profit; ia hanya mengurangi
entry lemah. Selama hasil paper masih rugi atau kriteria yang
disepakati belum terpenuhi, tidak pindah ke uang asli — kriteria
tidak digeser hanya karena tidak sabar.
