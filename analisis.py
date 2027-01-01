"""
analisis.py
Menghitung ringkasan dari data Google Trends.
Nilai Google Trends bersifat relatif (0-100): 100 = titik minat tertinggi dalam periode
dan wilayah yang dipilih, bukan jumlah pencarian sebenarnya.
"""
import numpy as np
import pandas as pd

from utilitas import daftar_kata_kunci, format_tanggal

NAMA_BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
              "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def kemiringan_tren(nilai):
    """Kemiringan garis lurus (regresi linear sederhana) memakai NumPy.
    Positif = cenderung naik, negatif = cenderung turun (satuan: poin per periode)."""
    y = np.asarray(nilai, dtype=float)
    if len(y) < 2:
        return 0.0
    x = np.arange(len(y))
    miring, _ = np.polyfit(x, y, 1)
    return float(miring)


def label_tren(miring, batas=0.1):
    if miring > batas:
        return "Naik"
    if miring < -batas:
        return "Turun"
    return "Stabil"


def ringkasan(df, n_awal_akhir=4):
    """Tabel ringkasan per kata kunci."""
    hasil = []
    n = min(n_awal_akhir, len(df))
    for kata in daftar_kata_kunci(df):
        nilai = df[kata]
        awal = nilai.head(n).mean()
        akhir = nilai.tail(n).mean()
        perubahan = (akhir - awal) / awal * 100 if awal > 0 else 0.0
        miring = kemiringan_tren(nilai)
        idx_puncak = nilai.idxmax()
        hasil.append({
            "Kata Kunci": kata,
            "Rata-rata": round(nilai.mean(), 1),
            "Tertinggi": round(nilai.max(), 1),
            "Tanggal Puncak": df.loc[idx_puncak, "Tanggal"],
            "Terendah": round(nilai.min(), 1),
            "Perubahan (%)": round(perubahan, 1),
            "Kemiringan": round(miring, 2),
            "Tren": label_tren(miring),
        })
    return (pd.DataFrame(hasil)
              .sort_values("Rata-rata", ascending=False)
              .reset_index(drop=True))


def porsi_minat(df):
    """Persentase porsi minat setiap kata kunci terhadap total (dalam %)."""
    total = df[daftar_kata_kunci(df)].sum()
    return (total / total.sum() * 100).round(1).sort_values(ascending=False)


def rata_bergerak(df, jendela=4):
    """Rata-rata bergerak (moving average) untuk menghaluskan grafik."""
    hasil = df.copy()
    for kata in daftar_kata_kunci(df):
        hasil[kata] = df[kata].rolling(jendela, min_periods=1).mean()
    return hasil


def rata_per_bulan(df):
    """Rata-rata minat per bulan. Baris = kata kunci, kolom = 'Jan 2026', 'Feb 2026', ..."""
    tabel = df.set_index("Tanggal")[daftar_kata_kunci(df)]
    bulanan = tabel.groupby(tabel.index.to_period("M")).mean().round(1)
    bulanan.index = [f"{NAMA_BULAN[p.month - 1]} {p.year}" for p in bulanan.index]
    return bulanan.T


def periode_teramai(df):
    """Tanggal ketika total minat semua kata kunci paling tinggi."""
    total = df[daftar_kata_kunci(df)].sum(axis=1)
    return df.loc[total.idxmax(), "Tanggal"]


def temuan(df):
    """Kalimat-kalimat kesimpulan otomatis (list of str)."""
    ring = ringkasan(df)
    porsi = porsi_minat(df)
    kalimat = []

    juara = ring.iloc[0]
    kalimat.append(f"{juara['Kata Kunci']} paling banyak dicari, dengan rata-rata minat "
                   f"{juara['Rata-rata']} dan porsi {porsi[juara['Kata Kunci']]}% dari total.")

    if len(ring) > 1:
        kedua = ring.iloc[1]
        selisih = juara["Rata-rata"] - kedua["Rata-rata"]
        kalimat.append(f"Posisi kedua {kedua['Kata Kunci']}, tertinggal {selisih:.1f} poin "
                       f"dari {juara['Kata Kunci']}.")

    naik = ring.sort_values("Kemiringan", ascending=False).iloc[0]
    if naik["Tren"] == "Naik":
        kalimat.append(f"Tren paling cepat naik: {naik['Kata Kunci']} "
                       f"(+{naik['Kemiringan']} poin per periode).")
    turun = ring.sort_values("Kemiringan").iloc[0]
    if turun["Tren"] == "Turun":
        kalimat.append(f"Tren paling cepat turun: {turun['Kata Kunci']} "
                       f"({turun['Kemiringan']} poin per periode).")

    kalimat.append(f"Minat tertinggi secara keseluruhan terjadi pada periode "
                   f"{format_tanggal(periode_teramai(df))}.")
    kalimat.append(f"Data mencakup {len(df)} periode, dari {format_tanggal(df['Tanggal'].min())} "
                   f"sampai {format_tanggal(df['Tanggal'].max())}.")
    return kalimat
