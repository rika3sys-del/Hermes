# HERMES — Agen Autopilot Rika

Hermes adalah kerangka agen pribadi Rika: memori, skill, jadwal, dan riset otomatis dalam satu repo. Dibangun bersama Lolo (Muse), dijalankan di Termux/komputer, dan dikembangkan bertahap.

## Kemampuan
- **Memori**: catatan persisten di `memory.md`
- **Skill**: modul tugas di folder `skills/` (riset pajangan, sinyal trading, caption affiliate)
- **Autopilot**: jadwal tugas di `jadwal.txt`, dijalankan `hermes/jadwal.py`
- **Riset dork**: query pencarian produk dari repo Repo-Google-dork
- **Laporan**: hasil tugas ditulis ke folder `laporan/`

## Menjalankan
```bash
python hermes/main.py status
python hermes/main.py riset-pajangan
python hermes/main.py sinyal
```

## Prinsip
1. Uang asli tidak pernah dieksekusi otomatis; manusia memegang tombol akhir.
2. Rahasia (password/token) tidak pernah disimpan di repo.
3. Setiap tugas terjadwal punya batas berhenti yang jelas.
