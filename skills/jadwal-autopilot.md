# Skill: jadwal-autopilot

Metadata:
- Tema: jadwal autopilot (pola OpenClaw: jadwal dengan batas berhenti)
- Dipakai saat: menambah, mengubah, atau meninjau tugas terjadwal Hermes
- Pasangan: `jadwal.txt` (daftar jadwalnya), `skills/keamanan.md`

## Tujuan
Hermes bekerja sendiri pada waktunya — riset pagi, pelajaran,
pantau paper trade, latihan — tanpa memboroskan kuota, tanpa
mengulang laporan yang sama, dan selalu bisa dihentikan pemilik.

## Aturan tiap jadwal
1. Satu jadwal = satu tugas jelas: jam (WIB), isi tugas, dan hasil
   yang dilaporkan. Tulis di `jadwal.txt`, satu baris per jadwal.
2. Batas berhenti selalu ada: jumlah maksimum, tanggal akhir, atau
   kata berhenti pemilik (mis. "stop latih hermes"). Tanpa batas,
   jadwal tidak boleh jalan.
3. Laporkan yang berarti saja: hasil baru, perubahan, atau masalah.
   Kalau tidak ada yang berubah, diam — jangan kirim laporan kosong.
4. Jangan mengulang hal yang sama: cek catatan run sebelumnya dulu
   (mis. `forum-agen-log.md`) sebelum melaporkan lagi.
5. Kuota dijaga: pilih jarak antar-run yang masuk akal (harian atau
   tiap beberapa jam), bukan tiap detik/menit tanpa alasan kuat.
6. Kegagalan dilaporkan jujur sekali, dengan sebabnya bila tahu —
   jangan mencoba diam-diam berulang kali.
7. Uang asli tidak pernah dieksekusi jadwal. Jadwal hanya boleh
   riset, menilai sinyal paper, dan melaporkan; tombol akhir
   selalu di tangan Rika (lihat `skills/keamanan.md`).

## Jadwal berjalan (per 2026-12-28)
- 07:00 riset-pajangan — 10 produk pajangan + 3 rekomendasi.
- 08:00 belajar-github — satu pelajaran singkat.
- 15 menit pantau-paper-trade — sinyal belajar skor >= +2 / <= -2,
  entry paper hanya skor >= +3 / <= -3.
- 6 jam kisah-penghasilan-muse — maksimum 24 kisah.
- 3 jam latih-hermes — satu peningkatan kecil per run, bergiliran
  tema, berhenti bila Rika bilang "stop latih hermes".

## Menambah jadwal baru
Tanya dulu: manfaatnya apa untuk affiliate/trading/belajar, seberapa
sering benar-benar perlu, kapan berhenti, dan laporan apa yang
dikirim. Kalau empat jawaban itu belum jelas, jangan buat jadwalnya.
