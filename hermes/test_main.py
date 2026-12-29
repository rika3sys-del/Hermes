#!/usr/bin/env python3
"""Tes otomatis Hermes. Jalankan: python -m unittest hermes.test_main

Atau dari folder hermes/: python -m unittest test_main
Tes tidak menyentuh uang, jaringan, atau data pribadi.
"""
import io
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import main  # noqa: E402


class TestHermes(unittest.TestCase):
    def test_status_menampilkan_skill_dan_jadwal(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            main.status()
        out = buf.getvalue()
        self.assertIn("HERMES aktif", out)
        self.assertIn("Skill:", out)
        self.assertIn("Jadwal:", out)

    def test_nama_aman_menolak_jalur_keluar(self):
        self.assertEqual(main.nama_aman("../Riset Pajangan!"), "riset-pajangan")
        with self.assertRaises(ValueError):
            main.nama_aman("///")

    def test_tugas_membuat_laporan_di_folder_laporan(self):
        with tempfile.TemporaryDirectory() as tmp:
            lama = main.ROOT
            main.ROOT = pathlib.Path(tmp)
            try:
                with redirect_stdout(io.StringIO()):
                    f = main.tugas("riset-pajangan")
            finally:
                main.ROOT = lama
            self.assertTrue(f.exists())
            self.assertEqual(f.parent.name, "laporan")
            self.assertIn("riset-pajangan", f.read_text())


if __name__ == "__main__":
    unittest.main()
