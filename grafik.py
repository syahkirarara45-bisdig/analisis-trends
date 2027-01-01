"""
grafik.py
Membuat grafik dengan Matplotlib.
Setiap fungsi mengembalikan objek Figure sehingga bisa ditampilkan di jendela aplikasi
maupun disimpan ke file PNG.
"""
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter
import matplotlib.dates as mdates

from utilitas import daftar_kata_kunci
from analisis import ringkasan, porsi_minat, rata_bergerak, rata_per_bulan

# Satu warna tetap untuk setiap kata kunci (urutan sama di semua grafik)
WARNA = ["#2F5E93", "#E07B39", "#3A9E6F", "#B5487E", "#8C6D1F"]


def warna_kata_kunci(df):
    return {k: WARNA[i % len(WARNA)] for i, k in enumerate(daftar_kata_kunci(df))}


BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def _label_tanggal(x, pos=None):
    """Label sumbu x dalam bahasa Indonesia, misalnya 'Mar 2026'."""
    t = mdates.num2date(x)
    return f"{BULAN[t.month - 1]} {t.year}"


def _rapikan(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)


def gambar_tren(ax, df, halus=False):
    data = rata_bergerak(df) if halus else df
    warna = warna_kata_kunci(df)
    for kata in daftar_kata_kunci(df):
        ax.plot(data["Tanggal"], data[kata], label=kata, color=warna[kata], linewidth=2)
    ax.xaxis.set_major_formatter(FuncFormatter(_label_tanggal))
    ax.set_title("Minat Pencarian dari Waktu ke Waktu" + (" (rata-rata 4 periode)" if halus else ""))
    ax.set_ylabel("Minat relatif (0-100)")
    ax.set_ylim(0, 105)
    ax.legend(frameon=False, ncol=min(5, len(daftar_kata_kunci(df))), loc="upper left")
    _rapikan(ax)


def gambar_rata_rata(ax, df):
    ring = ringkasan(df).sort_values("Rata-rata")
    warna = warna_kata_kunci(df)
    batang = ax.barh(ring["Kata Kunci"], ring["Rata-rata"],
                     color=[warna[k] for k in ring["Kata Kunci"]])
    ax.bar_label(batang, fmt="%.1f", padding=3)
    ax.set_title("Rata-rata Minat")
    ax.set_xlabel("Minat relatif (0-100)")
    ax.set_xlim(0, max(ring["Rata-rata"].max() * 1.15, 1))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def gambar_porsi(ax, df):
    porsi = porsi_minat(df).sort_values()
    warna = warna_kata_kunci(df)
    batang = ax.barh(porsi.index, porsi.values, color=[warna[k] for k in porsi.index])
    ax.bar_label(batang, fmt="%.1f%%", padding=3)
    ax.set_title("Porsi Minat dari Total")
    ax.set_xlabel("Persen (%)")
    ax.set_xlim(0, max(porsi.max() * 1.18, 1))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def gambar_bulanan(ax, df, fig):
    tabel = rata_per_bulan(df)
    gambar = ax.imshow(tabel.values, cmap="Blues", aspect="auto", vmin=0, vmax=100)
    ax.set_xticks(range(tabel.shape[1]))
    ax.set_xticklabels([k.split()[0] for k in tabel.columns], rotation=0)
    ax.set_yticks(range(tabel.shape[0]))
    ax.set_yticklabels(tabel.index)
    for i in range(tabel.shape[0]):
        for j in range(tabel.shape[1]):
            nilai = tabel.values[i, j]
            ax.text(j, i, f"{nilai:.0f}", ha="center", va="center", fontsize=9,
                    color="white" if nilai > 55 else "#222222")
    ax.set_title("Rata-rata Minat per Bulan")
    fig.colorbar(gambar, ax=ax, fraction=0.025, pad=0.02, label="Minat")


# ---------- Figure siap pakai untuk setiap tab aplikasi ----------

def figure_tren(df, halus=False):
    fig = Figure(figsize=(9, 4.8), dpi=100)
    gambar_tren(fig.add_subplot(111), df, halus)
    fig.tight_layout()
    return fig


def figure_perbandingan(df):
    fig = Figure(figsize=(9, 4.8), dpi=100)
    gambar_rata_rata(fig.add_subplot(121), df)
    gambar_porsi(fig.add_subplot(122), df)
    fig.tight_layout()
    return fig


def figure_bulanan(df):
    fig = Figure(figsize=(9, 4.8), dpi=100)
    gambar_bulanan(fig.add_subplot(111), df, fig)
    fig.tight_layout()
    return fig


def figure_dashboard(df, judul="Dashboard Analisis Google Trends"):
    """Dashboard 2 x 2 untuk disimpan sebagai PNG."""
    fig = Figure(figsize=(14, 9), dpi=100)
    fig.suptitle(judul, fontsize=16, fontweight="bold")
    gambar_tren(fig.add_subplot(2, 2, (1, 2)), df, halus=False)
    gambar_rata_rata(fig.add_subplot(2, 2, 3), df)
    gambar_bulanan(fig.add_subplot(2, 2, 4), df, fig)
    fig.tight_layout()
    return fig
