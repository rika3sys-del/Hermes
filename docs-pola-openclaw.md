# Pola OpenClaw untuk Hermes Rika

OpenClaw (github.com/openclaw/openclaw, MIT): agen AI open-source di komputer sendiri,
chat lewat WhatsApp/Telegram/Discord dll. Program gratis, model AI berbayar.

## Pola yang diadopsi Hermes
1. Gateway chat: satu agen, banyak pintu masuk (WhatsApp Muse saat ini).
2. Skill sebagai file markdown + metadata, katalog skill sendiri.
3. Memori & kredensial milik pemilik; rahasia tidak masuk repo.
4. Jadwal autopilot dengan batas berhenti dan laporan.
5. Keamanan: versi terbaru, izin seminimal mungkin, kode asing dibaca dulu sebelum dijalankan.

## Tidak diadopsi sekarang
- Instalasi OpenClaw penuh: butuh API model berbayar, fungsi tumpang tindih dengan Muse.
- Skill asing dari katalog publik tanpa audit.
