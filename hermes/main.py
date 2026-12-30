#!/usr/bin/env python3
"""Hermes — agen autopilot Rika (kerangka awal)."""
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def status():
    print("HERMES aktif", datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
    skills = sorted(p.stem for p in (ROOT / "skills").glob("*.md"))
    print("Skill:", ", ".join(skills) or "-")
    print("Jadwal:")
    jadwal = ROOT / "jadwal.txt"
    print(jadwal.read_text() if jadwal.exists() else "-")


def nama_aman(nama):
    """Nama laporan hanya huruf kecil, angka, dan tanda hubung.

    Mencegah nama seperti '../x' menulis berkas di luar folder laporan/.
    """
    bersih = re.sub(r"[^a-z0-9]+", "-", nama.lower()).strip("-")
    if not bersih:
        raise ValueError("Nama tugas kosong setelah dibersihkan.")
    return bersih


def tugas(nama):
    nama = nama_aman(nama)
    out = ROOT / "laporan"
    out.mkdir(exist_ok=True)
    f = out / f"{nama}-{datetime.date.today()}.md"
    f.write_text(
        f"# {nama} {datetime.date.today()}\n\n"
        "Dijalankan Hermes. Isi diisi Muse saat autopilot berjalan.\n"
    )
    print("Laporan dibuat:", f)
    return f


def trending_harian():
    """Ambil GitHub Trending dan tulis laporan bertanggalnya."""
    import trending

    return trending.tulis_laporan(ROOT)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "status":
        status()
    elif cmd == "trending":
        trending_harian()
    else:
        tugas(cmd)
