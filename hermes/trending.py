#!/usr/bin/env python3
"""GitHub Trending -> laporan markdown bertanggal.

Stdlib saja: tanpa dependency eksternal, tanpa API key.
Sumber utama: https://github.com/trending (HTML publik, parsing sederhana).
Cadangan offline: DAFTAR_STATIS (daftar 31 Des 2026).

Hanya metadata yang dicatat (nama repo, deskripsi, bahasa, bintang hari
ini). Kode repo asing tidak pernah disalin atau dijalankan dari sini.
"""
import datetime
import html
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL_TRENDING = "https://github.com/trending"
TANGGAL_STATIS = "2026-12-31"

# Daftar GitHub Trending 31 Des 2026 (cadangan saat offline).
DAFTAR_STATIS = [
    {
        "repo": "cursor/plugins",
        "deskripsi": "Cursor plugin specification and official plugins",
        "bahasa": "TypeScript",
        "bintang_hari": 2631,
    },
    {
        "repo": "0x0funky/agent-sprite-forge",
        "deskripsi": (
            "Agent skills that turn a request into 2D game art: characters, "
            "moves, maps, and now whole games you can play in the browser."
        ),
        "bahasa": "Python",
        "bintang_hari": 2252,
    },
    {
        "repo": "BitterSecurity/Decepticon",
        "deskripsi": "Autonomous Hacking Agent for Red Team",
        "bahasa": "Python",
        "bintang_hari": 2028,
    },
    {
        "repo": "mattpocock/skills",
        "deskripsi": "Skills for Real Engineers. Straight from my .agents directory.",
        "bahasa": "Shell",
        "bintang_hari": 1703,
    },
    {
        "repo": "pbakaus/impeccable",
        "deskripsi": (
            "The design vocabulary for your coding agent. Steer with polish "
            "and bolder, review with critique and audit, catch AI slop "
            "before it ships."
        ),
        "bahasa": "Rust",
        "bintang_hari": 1077,
    },
    {
        "repo": "thisnick/agent-wechat",
        "deskripsi": "Paused. Updates: thisnick.me/updates",
        "bahasa": "HTML",
        "bintang_hari": 978,
    },
    {
        "repo": "infiniflow/ragflow",
        "deskripsi": (
            "RAGFlow is an agent-native database: a Retrieval-Augmented "
            "Generation (RAG) engine that grew into context infrastructure."
        ),
        "bahasa": "Go",
        "bintang_hari": 626,
    },
    {
        "repo": "OpenBMB/VoxCPM",
        "deskripsi": (
            "VoxCPM2: Tokenizer-Free TTS for Multilingual Speech Generation, "
            "Creative Voice Design, and True-to-Life Cloning"
        ),
        "bahasa": "Python",
        "bintang_hari": 487,
    },
    {
        "repo": "opendatalab/MinerU",
        "deskripsi": (
            "Transforms complex documents like PDFs and Office docs into "
            "LLM-ready markdown/JSON for your Agentic workflows."
        ),
        "bahasa": "Python",
        "bintang_hari": 487,
    },
    {
        "repo": "coreyhaines31/marketingskills",
        "deskripsi": (
            "Marketing skills for Claude Code and AI agents. CRO, "
            "copywriting, SEO, analytics, and growth engineering."
        ),
        "bahasa": "JavaScript",
        "bintang_hari": 409,
    },
]


def bersihkan_teks(teks):
    """Buang tag HTML, ubah entitas, rapikan spasi."""
    teks = re.sub(r"<[^>]+>", " ", teks or "")
    teks = html.unescape(teks)
    return re.sub(r"\s+", " ", teks).strip()


def parse_trending(teks_html):
    """Ambil daftar repo dari HTML github.com/trending."""
    hasil = []
    artikel = re.findall(
        r'<article[^>]*class="[^"]*Box-row[^"]*"[^>]*>(.*?)</article>',
        teks_html,
        re.S,
    )
    for blok in artikel:
        nama = re.search(
            r'<h2[^>]*>.*?href="/([^"/?#]+)/([^"/?#]+)"', blok, re.S
        )
        if not nama:
            continue
        desk = re.search(
            r'<p[^>]*class="[^"]*col-9[^"]*"[^>]*>(.*?)</p>', blok, re.S
        )
        bahasa = re.search(
            r'itemprop="programmingLanguage"[^>]*>(.*?)</span>', blok, re.S
        )
        bintang = re.search(r"([\d.,]+)\s*stars?\s+today", blok)
        hasil.append(
            {
                "repo": f"{nama.group(1)}/{nama.group(2)}",
                "deskripsi": bersihkan_teks(desk.group(1)) if desk else "-",
                "bahasa": bersihkan_teks(bahasa.group(1)) if bahasa else "-",
                "bintang_hari": (
                    int(re.sub(r"[^\d]", "", bintang.group(1))) if bintang else 0
                ),
            }
        )
    return hasil


def ambil_trending(url=URL_TRENDING, timeout=15):
    """Ambil HTML halaman trending publik."""
    req = urllib.request.Request(
        url, headers={"User-Agent": "Hermes-trending/1.0"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as res:
        return res.read().decode("utf-8", "replace")


def daftar_trending(url=URL_TRENDING):
    """Coba ambil live; bila gagal atau kosong pakai daftar statis offline.

    Mengembalikan pasangan (daftar, sumber) dengan sumber "live" atau "statis".
    """
    try:
        daftar = parse_trending(ambil_trending(url))
        if daftar:
            return daftar, "live"
    except Exception:
        pass
    return [dict(r) for r in DAFTAR_STATIS], "statis"


def format_angka(n):
    return f"{int(n):,}".replace(",", ".")


def tulis_laporan(root=None, url=URL_TRENDING, hari=None):
    root = pathlib.Path(root) if root else ROOT
    hari = hari or datetime.date.today()
    daftar, sumber = daftar_trending(url)
    out = root / "laporan"
    out.mkdir(exist_ok=True)
    f = out / f"trending-github-{hari.isoformat()}.md"
    if sumber == "live":
        sumber_teks = "github.com/trending (HTML publik, diambil live)"
    else:
        sumber_teks = f"daftar statis offline ({TANGGAL_STATIS})"
    baris = [
        f"# GitHub Trending {hari.isoformat()}",
        "",
        f"Diambil: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}",
        f"Sumber: {sumber_teks}",
        "",
        "Hanya metadata (nama repo, deskripsi, bahasa, bintang hari ini).",
        "Kode repo asing tidak dijalankan atau disalin oleh Hermes;",
        "baca dan audit dulu sebelum dipakai (lihat skills/keamanan.md).",
        "",
        "| Repo | Deskripsi | Bahasa | Bintang hari ini |",
        "|---|---|---|---|",
    ]
    for r in daftar:
        desk = str(r.get("deskripsi") or "-").replace("|", "\\|")
        bah = str(r.get("bahasa") or "-").replace("|", "\\|")
        n = int(r.get("bintang_hari") or 0)
        bintang = f"+{format_angka(n)}" if n else "-"
        baris.append(f"| {r['repo']} | {desk} | {bah} | {bintang} |")
    baris.append("")
    f.write_text("\n".join(baris))
    print("Laporan dibuat:", f)
    return f


if __name__ == "__main__":
    tulis_laporan()
