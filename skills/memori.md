# Skill: memori

Metadata:
- Tema: memori persisten agen (pola OpenClaw: memori milik pemilik)
- Dipakai saat: mencatat keputusan, preferensi, dan hasil kerja supaya
  Hermes tidak mengulang pertanyaan yang sudah dijawab
- Pasangan: `memory.md` (isi memorinya), `skills/keamanan.md`

## Tujuan
Hermes mengingat hal yang penting dan tahan lama — format video,
aturan risiko, jadwal, keputusan — tanpa menyimpan rahasia dan tanpa
menumpuk catatan basi yang menyesatkan.

## Yang dicatat di memory.md
1. Keputusan pemilik: niche, format, ambang keputusan, batas berhenti.
2. Preferensi kerja: bahasa, gaya laporan, hal yang tidak disukai.
3. Keadaan proyek: repo, skill yang sudah ada, tugas yang berjalan.
4. Pelajaran dari hasil: hook yang menang, faktor sinyal yang sering
   benar/salah, kesalahan yang tidak boleh diulang.
Tulis singkat, satu fakta per baris, sertakan tanggal bila fakta bisa
berubah (mis. "per 2026-12-28").

## Yang tidak pernah dicatat
- Password, token, OTP, PIN, foto KTP, nomor HP, alamat, dan data
  pribadi lain. Repo ini publik (lihat `skills/keamanan.md`).
- Tebakan yang belum dikonfirmasi pemilik. Kalau belum pasti, tulis
  sebagai "belum dikonfirmasi", jangan ditulis sebagai fakta.
- Janji hasil (penghasilan, win rate) — catat hasil nyata saja.

## Cara memperbarui
1. Fakta baru yang menggantikan fakta lama: ganti barisnya, jangan
   menumpuk dua versi yang bertentangan.
2. Keputusan yang dibatalkan: hapus atau tandai "dibatalkan + tanggal",
   supaya autopilot tidak menjalankan aturan lama.
3. Tinjau berkala (mis. mingguan): buang yang sudah tidak berlaku,
   rapikan yang berulang. Memori pendek yang benar lebih berguna
   daripada memori panjang yang basi.
4. Sebelum bertindak dari memori, cek tanggalnya. Kalau sudah lama
   dan taruhannya besar (uang, akun, jadwal), konfirmasi dulu.

## Manfaat per tema
- Affiliate: format MASTER-V11, hook pemenang, dan produk yang sudah
  dibuat tidak perlu ditanyakan/dibuat ulang.
- Trading paper: ambang skor, rem risiko, dan batas berhenti selalu
  sama di setiap run, tidak berubah karena lupa.
- Autopilot: jadwal dan kata berhenti ("stop ...") tercatat, jadi
  tugas tidak jalan melebihi izin pemilik.
