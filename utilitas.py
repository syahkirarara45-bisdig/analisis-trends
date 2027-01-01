"""
utilitas.py
Membaca file CSV hasil unduhan Google Trends dan merapikannya menjadi DataFrame.

Contoh isi file Google Trends (bagian atasnya bisa berbeda-beda):

    Category: All categories

    Week,Shopee: (Indonesia),Tokopedia: (Indonesia)
    2026-01-04,63,33
    2026-01-11,64,<1
"""
import io
import os
import re

import pandas as pd

# Nama kolom waktu yang mungkin dipakai Google Trends (bahasa Inggris / Indonesia)
KOLOM_WAKTU = {"week", "day", "month", "time", "date",
               "minggu", "hari", "bulan", "waktu", "tanggal"}


def cari_baris_header(baris_baris):
    """Mencari nomor baris yang berisi judul kolom (misalnya 'Week,Shopee: (Indonesia)')."""
    for i, baris in enumerate(baris_baris):
        bagian = baris.split(",")
        if len(bagian) >= 2 and bagian[0].strip().lower() in KOLOM_WAKTU:
            return i
    # Cadangan: baris pertama yang berisi koma dan baris sesudahnya diawali tanggal
    for i, baris in enumerate(baris_baris[:-1]):
        if "," in baris and re.match(r"^\d{4}-\d{2}", baris_baris[i + 1]):
            return i
    return None


def rapikan_nama_kolom(nama):
    """'Shopee: (Indonesia)' -> 'Shopee'"""
    return re.sub(r":\s*\(.*\)\s*$", "", str(nama)).strip()


def ke_angka(nilai):
    """Google Trends menulis '<1' untuk minat yang sangat kecil. Kita anggap 0.5."""
    nilai = str(nilai).strip()
    if nilai == "<1":
        return 0.5
    try:
        return float(nilai)
    except ValueError:
        return 0.0


def baca_trends(nama_file):
    """
    Membaca file CSV Google Trends.
    Mengembalikan DataFrame dengan kolom 'Tanggal' + satu kolom per kata kunci (nilai 0-100).
    Menimbulkan FileNotFoundError / ValueError jika file tidak bisa dipakai.
    """
    if not os.path.exists(nama_file):
        raise FileNotFoundError(f"File tidak ditemukan: {nama_file}")

    with open(nama_file, "r", encoding="utf-8-sig") as f:
        teks = f.read()
    return baca_trends_teks(teks)


def baca_trends_teks(teks):
    """
    Sama seperti baca_trends(), tetapi menerima ISI file (teks), bukan nama file.
    Dipakai oleh streamlit_app.py karena file yang diunggah tidak disimpan ke disk.
    """
    baris_baris = teks.lstrip("\ufeff").splitlines()

    nomor_header = cari_baris_header(baris_baris)
    if nomor_header is None:
        raise ValueError("Format file tidak dikenali. Pastikan file berasal dari Google Trends "
                         "(menu 'Minat seiring waktu' -> ikon unduh).")

    teks_tabel = "\n".join(b for b in baris_baris[nomor_header:] if b.strip())
    df = pd.read_csv(io.StringIO(teks_tabel), dtype=str)

    if df.shape[1] < 2:
        raise ValueError("File harus berisi kolom waktu dan minimal satu kata kunci.")

    df = df.rename(columns={df.columns[0]: "Tanggal"})
    df.columns = ["Tanggal"] + [rapikan_nama_kolom(c) for c in df.columns[1:]]
    df["Tanggal"] = pd.to_datetime(df["Tanggal"], errors="coerce")
    df = df.dropna(subset=["Tanggal"])

    for kolom in df.columns[1:]:
        df[kolom] = df[kolom].map(ke_angka)

    if df.empty:
        raise ValueError("Tidak ada baris data yang bisa dibaca.")

    return df.sort_values("Tanggal").reset_index(drop=True)


def daftar_kata_kunci(df):
    """Nama-nama kata kunci (semua kolom selain Tanggal)."""
    return [k for k in df.columns if k != "Tanggal"]


def format_tanggal(tanggal):
    """Timestamp -> '12 Des 2026'"""
    bulan = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
             "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
    return f"{tanggal.day} {bulan[tanggal.month - 1]} {tanggal.year}"
