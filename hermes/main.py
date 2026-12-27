#!/usr/bin/env python3
"""Hermes — agen autopilot Rika (kerangka awal)."""
import sys, datetime, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def status():
    print("HERMES aktif", datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
    print("Skill:", ", ".join(p.stem for p in (ROOT/"skills").glob("*.md")) or "-")
    print("Jadwal:")
    print((ROOT/"jadwal.txt").read_text() if (ROOT/"jadwal.txt").exists() else "-")

def tugas(nama):
    out = ROOT/"laporan"; out.mkdir(exist_ok=True)
    f = out/f"{nama}-{datetime.date.today()}.md"
    f.write_text(f"# {nama} {datetime.date.today()}\n\nDijalankan Hermes. Isi diisi Muse saat autopilot berjalan.\n")
    print("Laporan dibuat:", f)

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    status() if cmd == "status" else tugas(cmd)
