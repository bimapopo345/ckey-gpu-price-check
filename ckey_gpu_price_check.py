#!/usr/bin/env python3
"""
Cek harga sewa GPU di https://ckey.vn/rent-gpu3/ dan rank pilihan:
  - termurah   : harga per jam terendah
  - terbagus   : skor performa tertinggi (tier GPU x jumlah kartu x bonus VRAM)
  - terworth it: nilai terbaik = skor performa / harga per jam

Sumber data (live, client-side API yang dipakai halaman):
  https://ckey.vn/id/ajax/get-gpu3?gpu=<nama-model>

Contoh pakai:
    python ckey_gpu_price_check.py
    python ckey_gpu_price_check.py --model "RTX 4090" "H100"
    python ckey_gpu_price_check.py --save-json gpu_pricing_result.json
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)
BASE_URL = "https://ckey.vn/id/ajax/get-gpu3?gpu="

# Default daftar model GPU yang dicek (disesuaikan dengan nama yang ada di ckey.vn)
DEFAULT_MODELS = [
    "RTX 4090", "RTX 4080", "RTX 4070 SUPER", "RTX 4060", "RTX 4060 Ti",
    "RTX 5080", "RTX 3090", "RTX 3080", "RTX A6000", "RTX A4000",
    "H100", "H200", "B200", "B300", "GB300",
    "A100", "L40S", "A30", "A10", "A40", "T4", "V100", "L4",
]

# Skor basis performa per kartu (0-100), mengikuti generasi/kelas GPU.
# Kunci yang lebih panjang dicoba dulu agar "RTX A4000" tidak salah cocok "A40".
TIER_SCORE = {
    "B300": 100, "GB300": 100,
    "H200": 97,
    "B200": 95,
    "H100": 90,
    "A100": 85,
    "L40S": 75,
    "RTX A6000": 70,
    "RTX A4000": 65, "A40": 65,
    "A30": 60,
    "RTX 4090": 55,
    "RTX 5080": 52,
    "RTX 3090": 50,
    "RTX 4080": 48,
    "RTX 4070 SUPER": 44,
    "RTX 4060 Ti": 38,
    "RTX 3080": 36,
    "RTX 4060": 32,
    "T4": 25,
    "V100": 22,
    "A10": 20,
    "L4": 18,
}


def tier_score(gpu_name):
    """Skor performa dasar untuk satu kartu GPU berdasarkan nama model."""
    name = (gpu_name or "").upper()
    for key in sorted(TIER_SCORE.keys(), key=len, reverse=True):
        if key in name:
            return TIER_SCORE[key]
    return 15  # default untuk model yang tidak diketahui


def parse_price(price_text):
    """
    Ubah teks harga seperti '4204.878 Rp/jam' atau '1.200.000' jadi float (IDR/jam).
    - tidak ada koma: titik = desimal
    - 1 titik saja: desimal
    - >1 titik: pemisah ribuan (buang titik)
    - ada koma: format IDR (titik ribuan, koma desimal)
    """
    if not price_text:
        return None
    m = re.search(r"[\d.,]+", price_text)
    if not m:
        return None
    token = m.group(0)
    dots = token.count(".")
    commas = token.count(",")
    if commas > 0 and dots > 0:
        token = token.replace(".", "").replace(",", ".")
    elif commas > 0:
        token = token.replace(",", ".")
    elif dots > 1:
        token = token.replace(".", "")
    try:
        return float(token)
    except ValueError:
        return None


def fetch_gpu(model):
    """Ambil daftar instance GPU untuk satu model dari API ckey.vn."""
    url = BASE_URL + urllib.parse.quote(model)
    req = urllib.request.Request(
        url,
        headers={"User-Agent": UA, "X-Requested-With": "XMLHttpRequest"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError) as exc:
        print(f"  [gagal ambil] {model}: {exc}", file=sys.stderr)
        return []

    items = data.get("items", []) if isinstance(data, dict) else []
    out = []
    for it in items:
        price = parse_price(it.get("price", ""))
        if price is None:
            price = it.get("raw_price")
        out.append(
            {
                "model": it.get("gpu_name", model) or model,
                "tier": it.get("tier", "spot"),
                "price_per_hour": float(price) if price else None,
                "price_text": it.get("price", ""),
                "raw_price_day": it.get("raw_price_day"),
                "vram_gb": it.get("vram_gb"),
                "gpu_count": int(it.get("gpu_count") or 1),
                "cpu": it.get("cpu", "") or "",
                "cpu_cores": it.get("cpu_cores", "") or "",
                "ram_gb": it.get("ram_gb"),
                "location": it.get("location", "") or "",
                "region": it.get("region_label", "") or "",
                "auto_renew": bool(it.get("auto_renew_supported", False)),
                "max_duration": it.get("max_duration"),
                "review_avg": it.get("review_avg", 0) or 0,
                "review_count": it.get("review_count", 0) or 0,
                "source_model": model,
            }
        )
    return out


def performance_score(item):
    """Skor performa total instance: tier x jumlah kartu x bonus VRAM (maks 1.5x)."""
    base = tier_score(item["model"])
    count = item["gpu_count"] or 1
    vram = item["vram_gb"] or 0
    vram_bonus = 1.0 + min(vram, 256) / 512.0
    return base * count * vram_bonus


def worth_it_score(item):
    """Nilai terbaik = skor performa per rupiah (semakin tinggi semakin worth it)."""
    price = item["price_per_hour"]
    if not price or price <= 0:
        return 0.0
    return performance_score(item) / price


def collect(models):
    """Amlokkan semua model dan gabungkan hasil instance."""
    all_items = []
    for model in models:
        items = fetch_gpu(model)
        print(f"  {model}: {len(items)} instance ditemukan")
        all_items.extend(items)
    return all_items


def rank_termurah(items):
    valid = [i for i in items if i["price_per_hour"]]
    return sorted(valid, key=lambda i: i["price_per_hour"])[:10]


def rank_terbagus(items):
    scored = [(performance_score(i), i) for i in items]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [i for _, i in scored][:10]


def rank_worth_it(items):
    valid = [i for i in items if i["price_per_hour"]]
    scored = [(worth_it_score(i), i) for i in valid]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [i for _, i in scored][:10]


def fmt_price(item):
    p = item["price_per_hour"]
    if p is None:
        return "-"
    return f"{p:,.0f} IDR/jam"


def fmt_row(i, idx):
    return (
        f"{idx:>2}. {i['model']:<28} "
        f"tier={i['tier']:<5} "
        f"harga={fmt_price(i):>14} "
        f"VRAM={i['vram_gb'] or '-':>4}GB "
        f"x{i['gpu_count']} "
        f"lokasi={i['location'] or '-':<3} "
        f"skor={performance_score(i):6.1f} "
        f"worth={worth_it_score(i):.4f}"
    )


def print_section(title, rows):
    print(f"\n{'='*78}")
    print(f"  {title}")
    print(f"{'='*78}")
    if not rows:
        print("  (tidak ada data)")
        return
    for idx, i in enumerate(rows, 1):
        print("  " + fmt_row(i, idx))


def build_report(models, items):
    lines = []
    lines.append("# Cek Harga Sewa GPU — ckey.vn")
    lines.append("")
    lines.append(f"Sumber: https://ckey.vn/rent-gpu3/ (API `get-gpu3`, live)")
    lines.append(f"Diambil: {datetime.now(timezone.utc).isoformat()}")
    lines.append(f"Model yang dicek: {', '.join(models)}")
    lines.append(f"Total instance ditemukan: {len(items)}")
    lines.append("")
    lines.append("Metode penilaian:")
    lines.append("- **termurah**: harga sewa per jam terendah (IDR/jam).")
    lines.append(
        "- **terbagus**: skor performa = tierGPU × jumlahKartu × bonusVRAM "
        "(bonus VRAM maks 1.5×)."
    )
    lines.append(
        "- **terworth it**: skor performa dibagi harga per jam "
        "(semakin tinggi = semakin hemat per performa)."
    )
    lines.append("")

    for title, rows in [
        ("## 🏷️ Termurah (harga per jam terendah)", rank_termurah(items)),
        ("## 🚀 Terbagus (skor performa tertinggi)", rank_terbagus(items)),
        ("## 💎 Terworth It (nilai terbaik per rupiah)", rank_worth_it(items)),
    ]:
        lines.append(title)
        lines.append("")
        lines.append(
            "| No | Model | Tier | Harga/jam | VRAM | Jumlah | Lokasi | Skor | Worth-it |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for idx, i in enumerate(rows, 1):
            lines.append(
                f"| {idx} | {i['model']} | {i['tier']} | "
                f"{fmt_price(i)} | {i['vram_gb'] or '-'} GB | {i['gpu_count']} | "
                f"{i['location'] or '-'} | {performance_score(i):.1f} | {worth_it_score(i):.4f} |"
            )
        lines.append("")

    lines.append("## Catatan")
    lines.append("- Semua harga diambil langsung dari API ckey.vn (Rupiah per jam, tier Spot).")
    lines.append("- Harga dapat berubah sewaktu-waktu sesuai ketersediaan provider.")
    lines.append(
        "- 'Terbagus' mengutamakan performa mentah, bukan efisiensi biaya; "
        "gunakan 'Terworth It' untuk pilihan hemat."
    )
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(
        description="Cek dan rank harga sewa GPU di ckey.vn (termurah / terbagus / terworth it)"
    )
    ap.add_argument(
        "model",
        nargs="*",
        help="Nama model GPU (default: daftar bawaan)",
    )
    ap.add_argument(
        "--save-json",
        metavar="FILE",
        default="gpu_pricing_result.json",
        help="Simpan hasil mentah ke JSON (default: gpu_pricing_result.json)",
    )
    ap.add_argument(
        "--save-md",
        metavar="FILE",
        default="gpu_pricing_report.md",
        help="Simpan laporan Markdown (default: gpu_pricing_report.md)",
    )
    ap.add_argument(
        "--no-save",
        action="store_true",
        help="Jangan simpan file hasil, hanya tampilkan di layar",
    )
    args = ap.parse_args()

    models = args.model if args.model else DEFAULT_MODELS
    print(f"Mengambil harga GPU dari ckey.vn untuk {len(models)} model...\n")
    items = collect(models)

    if not items:
        print("Tidak ada data GPU yang ditemukan.", file=sys.stderr)
        sys.exit(1)

    print_section("TERMURAH (harga per jam terendah)", rank_termurah(items))
    print_section("TERBAGUS (skor performa tertinggi)", rank_terbagus(items))
    print_section("TERWORTH IT (nilai terbaik per rupiah)", rank_worth_it(items))

    if not args.no_save:
        report = build_report(models, items)
        with open(args.save_md, "w", encoding="utf-8") as f:
            f.write(report)
        with open(args.save_json, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
        print(f"\n[disimpan] laporan -> {args.save_md}")
        print(f"[disimpan] data mentah -> {args.save_json}")


if __name__ == "__main__":
    main()
