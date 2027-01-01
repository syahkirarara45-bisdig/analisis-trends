"""
laporan.py
Menyusun laporan dan menyimpannya ke file: TXT, Excel, dan PNG.
"""
import os
from datetime import datetime

import pandas as pd

from utilitas import format_tanggal
from analisis import ringkasan, porsi_minat, rata_per_bulan, temuan
from grafik import figure_dashboard


def teks_laporan(df, nama_sumber=""):
    """Laporan dalam bentuk teks biasa."""
    ring = ringkasan(df)
    baris = [
        "LAPORAN ANALISIS GOOGLE TRENDS",
        "=" * 60,
        f"Sumber data : {nama_sumber}",
        f"Periode     : {format_tanggal(df['Tanggal'].min())} - {format_tanggal(df['Tanggal'].max())}",
        f"Dibuat      : {datetime.now().strftime('%d-%m-%Y %H:%M')}",
        "",
        "RINGKASAN PER KATA KUNCI",
        "-" * 60,
        f"{'Kata Kunci':<16}{'Rata2':>7}{'Puncak':>8}  {'Tgl Puncak':<13}{'Tren':<7}",
    ]
    for _, r in ring.iterrows():
        baris.append(f"{r['Kata Kunci'][:15]:<16}{r['Rata-rata']:>7.1f}{r['Tertinggi']:>8.0f}  "
                     f"{format_tanggal(r['Tanggal Puncak']):<13}{r['Tren']:<7}")
    baris += ["", "TEMUAN", "-" * 60]
    baris += [f"{i}. {k}" for i, k in enumerate(temuan(df), start=1)]
    baris += ["", "Catatan: nilai Google Trends bersifat relatif (0-100), bukan jumlah pencarian."]
    return "\n".join(baris)


def simpan_semua(df, folder, nama_sumber=""):
    """Menyimpan laporan.txt, hasil_analisis.xlsx, dan dashboard.png ke folder.
    Mengembalikan list path file yang dibuat."""
    os.makedirs(folder, exist_ok=True)
    awalan = os.path.splitext(os.path.basename(nama_sumber))[0] or "trends"
    path_txt = os.path.join(folder, f"{awalan}_laporan.txt")
    path_xlsx = os.path.join(folder, f"{awalan}_hasil_analisis.xlsx")
    path_png = os.path.join(folder, f"{awalan}_dashboard.png")

    with open(path_txt, "w", encoding="utf-8") as f:
        f.write(teks_laporan(df, nama_sumber))

    ring = ringkasan(df).copy()
    ring["Tanggal Puncak"] = ring["Tanggal Puncak"].dt.date
    data = df.copy()
    data["Tanggal"] = data["Tanggal"].dt.date
    with pd.ExcelWriter(path_xlsx) as penulis:
        ring.to_excel(penulis, sheet_name="Ringkasan", index=False)
        porsi_minat(df).rename("Porsi (%)").to_excel(penulis, sheet_name="Porsi Minat")
        rata_per_bulan(df).to_excel(penulis, sheet_name="Per Bulan")
        data.to_excel(penulis, sheet_name="Data", index=False)

    fig = figure_dashboard(df)
    fig.savefig(path_png, dpi=120, bbox_inches="tight")

    return [path_txt, path_xlsx, path_png]
