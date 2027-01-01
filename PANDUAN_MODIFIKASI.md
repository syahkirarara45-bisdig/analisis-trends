# Panduan Mengubah Kode Aplikasi Web Analisis Google Trends

Panduan ini berisi **12 latihan** untuk tugas UAS, dibagi menjadi tiga level. Setiap latihan ditulis dalam bentuk **"cari kode ini, ganti menjadi ini"**.

| Level | Isi | Latihan |
|---|---|---|
| **Level 1** (mudah) | Nama aplikasi, warna, judul grafik, tema | 1–4 |
| **Level 2** (sedang) | Dashboard, diagram lingkaran, gaya grafik, identitas, temuan baru | 5–9 |
| **Level 3** (tantangan) | Tab baru, filter kata kunci, satu fitur lanjutan | 10–12 |

> Nilai UAS mengikuti **level tertinggi yang diselesaikan seluruhnya**. Kerjakan berurutan dari Level 1. Lihat Rubrik Penilaian untuk rentang nilai setiap level.

---

## Daftar Isi
- [A. Sebelum Mengubah Kode](#a-sebelum-mengubah-kode)
- [B. Peta File: Ubah Apa di Mana](#b-peta-file-ubah-apa-di-mana)
- [C. Langkah Wajib: Memasang Data Anda Sendiri](#c-langkah-wajib-memasang-data-anda-sendiri)
- [D. Level 1: Tampilan Dasar (Latihan 1–4)](#d-level-1-tampilan-dasar-latihan-14)
- [E. Level 2: Grafik, Dashboard, dan Analisis (Latihan 5–9)](#e-level-2-grafik-dashboard-dan-analisis-latihan-59)
- [F. Level 3: Fitur Baru (Latihan 10–12)](#f-level-3-fitur-baru-latihan-1012)
- [G. Setelah Mengubah Kode](#g-setelah-mengubah-kode)
- [H. Error yang Sering Muncul Saat Mengedit](#h-error-yang-sering-muncul-saat-mengedit)
- [I. Daftar Latihan dan Bukti yang Dikumpulkan](#i-daftar-latihan-dan-bukti-yang-dikumpulkan)
- [Lampiran: Referensi Warna](#lampiran-referensi-warna)

---

## A. Sebelum Mengubah Kode

**Ada dua cara mengedit kode. Pilih salah satu:**

| | Cara 1: di laptop (disarankan) | Cara 2: langsung di GitHub |
|---|---|---|
| Alat | VS Code + Python (lihat `PANDUAN_INSTALASI.md`) | Browser saja |
| Melihat hasil | Langsung di `http://localhost:8501` | Di link aplikasi online, sekitar 1 menit setelah disimpan |
| Kelebihan | Error cepat terlihat dan diperbaiki | Tidak perlu menginstal apa pun |
| Setelah selesai | Unggah file yang diubah ke GitHub | Sudah otomatis online |

**Aturan aman mengedit:**
1. **Buat cadangan.** Di laptop: salin folder proyek menjadi `trends_online_asli`. Di GitHub: riwayat perubahan tersimpan otomatis (tab **History** di setiap file).
2. **Cari kode dengan `Ctrl + F`** (Mac: `Command + F`). Panduan ini menyebut teks yang dicari, bukan nomor baris, karena nomor baris bergeser setelah kode diubah.
3. **Ubah satu hal, lalu lihat hasilnya.** Jika error, Anda langsung tahu penyebabnya.
4. **Jaga indentasi (spasi di awal baris).** Baris baru harus sejajar dengan baris di atas atau bawahnya. Gunakan spasi, bukan Tab.

**Melihat hasil di laptop:** jalankan `streamlit run streamlit_app.py` (Mac: `python3 -m streamlit run streamlit_app.py`). Setiap kali file disimpan, muncul tulisan **Source file changed** di kanan atas halaman. Klik **Always rerun** agar halaman diperbarui otomatis setiap kali Anda menyimpan.

---

## B. Peta File: Ubah Apa di Mana

| Ingin mengubah | File | Cari teks ini |
|---|---|---|
| Nama aplikasi, kalimat pembuka, nama tab | `streamlit_app.py` | `BAGIAN 1. PENGATURAN` |
| Isi panel kiri | `streamlit_app.py` | `BAGIAN 3` |
| Angka utama di atas tab | `streamlit_app.py` | `BAGIAN 5` |
| Isi setiap tab, menambah tab | `streamlit_app.py` | `BAGIAN 6` |
| Warna garis/batang setiap kata kunci | `grafik.py` | `WARNA = [` |
| Judul grafik | `grafik.py` | `ax.set_title(` |
| Warna peta panas (tab Per Bulan) | `grafik.py` | `cmap="Blues"` |
| Susunan dashboard | `grafik.py` | `def figure_dashboard` |
| Tema warna halaman | `.streamlit/config.toml` | file baru (Latihan 4) |
| Batas Naik/Turun/Stabil, kalimat temuan | `analisis.py` | `def label_tren`, `def temuan` |
| Isi laporan TXT | `laporan.py` | `def teks_laporan` |
| Data yang dianalisis | folder `data/` | file `.csv` |

---

## C. Langkah Wajib: Memasang Data Anda Sendiri

Kerjakan ini sebelum Latihan 1. Semua latihan memakai data Anda, bukan data contoh.

1. Unduh data dari **trends.google.com** sesuai topik Anda (nomor topik = angka terakhir NIM, lihat Rubrik). Caranya ada di `README.md` bagian 5.
2. Ganti nama file agar jelas, misalnya `marketplace_2026.csv`. Gunakan huruf kecil, angka, dan `_`, tanpa spasi.
3. Masukkan file ke folder `data/`.
4. **Hapus dua file contoh** (`contoh_ecommerce_2026.csv` dan `contoh_kuliner_2026.csv`) dari folder `data/`, supaya data Anda yang tampil pertama kali saat aplikasi dibuka.
   - Di laptop: hapus seperti file biasa.
   - Di GitHub: klik nama file → ikon **...** (titik tiga) di kanan atas → **Delete file** → **Commit changes**.
5. Jalankan aplikasi. Pastikan nama file Anda muncul di panel kiri dan kata kunci Anda tampil di tabel Ringkasan.

---

## D. Level 1: Tampilan Dasar (Latihan 1–4)

### Latihan 1. Nama aplikasi, kalimat pembuka, dan nama tab
**File:** `streamlit_app.py`, bagian `BAGIAN 1. PENGATURAN`
```python
NAMA_APLIKASI = "Analisis Google Trends"
SUBJUDUL = "Membandingkan minat pencarian beberapa kata kunci dari data Google Trends."
NAMA_TAB = ["Ringkasan", "Grafik Tren", "Perbandingan", "Per Bulan", "Data", "Unduh Laporan"]
```
Contoh perubahan:
```python
NAMA_APLIKASI = "TrendScope: Persaingan Marketplace"
SUBJUDUL = "Minat pencarian marketplace di Indonesia, Januari-Desember 2026."
NAMA_TAB = ["Ringkasan", "Tren Mingguan", "Siapa Unggul", "Pola Bulanan", "Data", "Unduh"]
```
- `NAMA_APLIKASI` tampil sebagai judul halaman dan nama di tab browser.
- `NAMA_TAB` harus tetap berisi **6 nama**, berurutan sesuai isinya: Ringkasan, Grafik Tren, Perbandingan, Per Bulan, Data, Unduh Laporan.

### Latihan 2. Warna setiap kata kunci
**File:** `grafik.py`
```python
WARNA = ["#2F5E93", "#E07B39", "#3A9E6F", "#B5487E", "#8C6D1F"]
```
- Warna pertama untuk kata kunci pertama di file CSV, warna kedua untuk kata kunci kedua, dan seterusnya. Sediakan 5 warna.
- Bisa memakai kode hex (`"#FF5733"`) atau nama bahasa Inggris (`"red"`, `"teal"`).

Contoh warna sesuai merek (urutan harus sama dengan urutan kata kunci di Google Trends):
```python
WARNA = ["#EE4D2D", "#000000", "#42B549", "#0F146D", "#0095DA"]
#         Shopee     TikTok     Tokopedia  Lazada     Blibli
```

### Latihan 3. Judul grafik dan dashboard
**File:** `grafik.py`. Cari setiap `ax.set_title(`, misalnya:
```python
ax.set_title("Rata-rata Minat")
```
Ganti agar sesuai topik Anda:
```python
ax.set_title("Rata-rata Minat Pencarian Marketplace 2026", fontsize=13, fontweight="bold")
```
Judul dashboard (gambar PNG yang diunduh):
```python
def figure_dashboard(df, judul="Dashboard Analisis Google Trends"):
```
ganti menjadi, misalnya:
```python
def figure_dashboard(df, judul="Persaingan Marketplace Indonesia 2026"):
```
Ada **5 judul** yang diganti: 4 judul grafik (`Minat Pencarian dari Waktu ke Waktu`, `Rata-rata Minat`, `Porsi Minat dari Total`, `Rata-rata Minat per Bulan`) dan 1 judul dashboard.

### Latihan 4. Tema warna halaman dan warna peta panas
**a. Tema halaman.** Buat folder baru bernama **`.streamlit`** (diawali titik) di folder proyek, lalu buat file **`config.toml`** di dalamnya:
```toml
[theme]
primaryColor = "#EE4D2D"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#FFF3EF"
textColor = "#222222"
font = "sans serif"
```
| Pengaturan | Mengubah |
|---|---|
| `primaryColor` | Warna tombol, pilihan aktif, dan garis tab yang dipilih |
| `backgroundColor` | Warna latar halaman utama |
| `secondaryBackgroundColor` | Warna latar panel kiri dan kotak tabel |
| `textColor` | Warna tulisan |
| `font` | Jenis huruf: `"sans serif"`, `"serif"`, atau `"monospace"` |

- Di laptop: buat folder dan file lewat VS Code (klik kanan di panel file → **New Folder** / **New File**).
- Di GitHub: **Add file → Create new file**, ketik `.streamlit/config.toml` di kolom nama file, tempel isinya, lalu **Commit changes**.
- Di laptop, hentikan aplikasi (`Ctrl + C`) lalu jalankan ulang agar tema terbaca.

**b. Warna peta panas.** **File:** `grafik.py`
```python
gambar = ax.imshow(tabel.values, cmap="Blues", aspect="auto", vmin=0, vmax=100)
```
Ganti `"Blues"` dengan `"Oranges"`, `"Greens"`, `"Purples"`, `"Reds"`, `"YlOrRd"`, atau `"viridis"`. Pastikan angka di dalam kotak tetap terbaca. Jika tidak, ubah angka `55` pada baris `color="white" if nilai > 55 else "#222222"`.

---

## E. Level 2: Grafik, Dashboard, dan Analisis (Latihan 5–9)

### Latihan 5. Dashboard empat grafik
**File:** `grafik.py`, fungsi `figure_dashboard`. Cari:
```python
gambar_tren(fig.add_subplot(2, 2, (1, 2)), df, halus=False)
gambar_rata_rata(fig.add_subplot(2, 2, 3), df)
gambar_bulanan(fig.add_subplot(2, 2, 4), df, fig)
```
Ganti dengan:
```python
gambar_tren(fig.add_subplot(2, 2, 1), df, halus=False)
gambar_rata_rata(fig.add_subplot(2, 2, 2), df)
gambar_porsi(fig.add_subplot(2, 2, 3), df)
gambar_bulanan(fig.add_subplot(2, 2, 4), df, fig)
```
`fig.add_subplot(baris, kolom, posisi)`: kanvas dibagi 2 × 2, dengan posisi 1 kiri atas, 2 kanan atas, 3 kiri bawah, 4 kanan bawah.
```
Sebelum:                 Sesudah:
+-------------------+    +---------+---------+
|       Tren        |    |  Tren   |  Rata2  |
+---------+---------+    +---------+---------+
|  Rata2  | Bulanan |    |  Porsi  | Bulanan |
+---------+---------+    +---------+---------+
```
Hasilnya terlihat di tab **Unduh Laporan**, bagian Dashboard. Jika tulisan bertumpuk, perbesar `figsize=(14, 9)` di baris atasnya, misalnya `figsize=(16, 10)`.

### Latihan 6. Diagram lingkaran
**File:** `grafik.py`

**Langkah 1:** tambahkan fungsi ini di bawah fungsi `gambar_porsi`:
```python
def gambar_pie(ax, df):
    porsi = porsi_minat(df)
    warna = warna_kata_kunci(df)
    _, _, persen = ax.pie(porsi.values, labels=porsi.index, autopct="%.1f%%", startangle=90,
                          colors=[warna[k] for k in porsi.index],
                          wedgeprops={"edgecolor": "white", "linewidth": 2})
    for teks in persen:
        teks.set_color("white")
        teks.set_fontweight("bold")
    ax.set_title("Porsi Minat dari Total")
```
**Langkah 2:** di fungsi `figure_perbandingan`, ganti:
```python
gambar_porsi(fig.add_subplot(122), df)
```
menjadi:
```python
gambar_pie(fig.add_subplot(122), df)
```
Hasilnya terlihat di tab **Perbandingan**. Angka persen ditulis putih agar terbaca di potongan berwarna gelap.

### Latihan 7. Gaya garis dan letak legenda
**File:** `grafik.py`, fungsi `gambar_tren`
```python
ax.plot(data["Tanggal"], data[kata], label=kata, color=warna[kata], linewidth=2)
```
ganti menjadi:
```python
ax.plot(data["Tanggal"], data[kata], label=kata, color=warna[kata],
        linewidth=3, marker="o", markersize=4)
```
Pilihan `marker`: `"o"` (bulat), `"s"` (kotak), `"^"` (segitiga). Bisa ditambah `linestyle="--"` untuk garis putus-putus.

Letak legenda, di fungsi yang sama:
```python
ax.legend(frameon=False, ncol=min(5, len(daftar_kata_kunci(df))), loc="upper left")
```
Ganti `loc="upper left"` dengan `"upper right"`, `"lower left"`, `"lower right"`, atau `"best"`. Pilih posisi yang tidak menutupi garis.

### Latihan 8. Identitas pembuat di halaman dan laporan
**a. Di halaman.** **File:** `streamlit_app.py`, bagian `BAGIAN 4`. Cari:
```python
st.write(SUBJUDUL)
```
Tambahkan satu baris di bawahnya:
```python
st.write(SUBJUDUL)
st.caption("Dibuat oleh: Ayu Lestari (2501001) - Bisnis Digital")
```
**b. Di laporan TXT.** **File:** `laporan.py`, fungsi `teks_laporan`. Cari baris:
```python
        f"Dibuat      : {datetime.now().strftime('%d-%m-%Y %H:%M')}",
```
Tambahkan di bawahnya (perhatikan 8 spasi di awal dan koma di akhir):
```python
        "Disusun oleh: Ayu Lestari (2501001)",
        "Topik       : Marketplace",
```
Ganti nama, NIM, dan topik dengan milik Anda. Periksa hasilnya di tab **Unduh Laporan**, bagian Pratinjau laporan.

### Latihan 9. Kalimat temuan baru
**File:** `analisis.py`, fungsi `temuan`. Tambahkan sebelum baris `return kalimat` (4 spasi di awal):
```python
    terendah = ring.iloc[-1]
    kalimat.append(f"Kata kunci yang paling jarang dicari adalah {terendah['Kata Kunci']} "
                   f"dengan rata-rata {terendah['Rata-rata']}.")
```
Contoh di atas boleh dipakai untuk mencoba, tetapi **untuk nilai penuh buat minimal satu kalimat temuan Anda sendiri**. Ide:
- Selisih antara kata kunci tertinggi dan terendah.
- Bulan dengan rata-rata minat tertinggi (petunjuk: `rata_per_bulan(df)`).
- Kata kunci dengan perubahan (%) terbesar (petunjuk: kolom `"Perubahan (%)"` di `ring`).

Kolom yang tersedia di `ring`: `Kata Kunci`, `Rata-rata`, `Tertinggi`, `Tanggal Puncak`, `Terendah`, `Perubahan (%)`, `Kemiringan`, `Tren`.

---

## F. Level 3: Fitur Baru (Latihan 10–12)

### Latihan 10. Tab "Tentang"
**File:** `streamlit_app.py`

**Langkah 1:** di `BAGIAN 1`, tambahkan nama tab ketujuh di akhir `NAMA_TAB`:
```python
NAMA_TAB = ["Ringkasan", "Grafik Tren", "Perbandingan", "Per Bulan", "Data", "Unduh Laporan", "Tentang"]
```
**Langkah 2:** di **akhir file**, tambahkan (tanpa spasi di awal baris `with`):
```python
with tabs[6]:   # Tentang
    st.subheader("Tentang Aplikasi")
    st.markdown(
        "**Dibuat oleh:** Ayu Lestari (2501001)  \n"
        "**Topik:** Persaingan marketplace di Indonesia  \n"
        "**Sumber data:** Google Trends, wilayah Indonesia, 12 bulan terakhir, diunduh 5 Januari 2027  \n"
        "**Kata kunci:** Shopee, TikTok Shop, Tokopedia, Blibli"
    )
```
- `tabs[6]` adalah tab ketujuh, karena hitungan dimulai dari 0.
- Dua spasi sebelum `\n` membuat baris baru di tampilan.
- Isi dengan data Anda sendiri. Boleh ditambah penjelasan singkat tujuan aplikasi.

### Latihan 11. Filter kata kunci
Membuat kotak pilihan di panel kiri untuk menampilkan atau menyembunyikan kata kunci tertentu. Semua tabel dan grafik ikut berubah.

**File:** `streamlit_app.py`, bagian `BAGIAN 4`. Cari:
```python
kata_kunci = daftar_kata_kunci(df)
ring = ringkasan(df)
```
Sisipkan kode berikut **tepat di atas** dua baris tersebut:
```python
with st.sidebar:
    pilihan = st.multiselect("Tampilkan kata kunci", daftar_kata_kunci(df),
                             default=daftar_kata_kunci(df))
if not pilihan:
    st.warning("Pilih minimal satu kata kunci di panel kiri.")
    st.stop()
df = df[["Tanggal"] + pilihan]
```
Penjelasan:
- `st.multiselect` membuat kotak pilihan berisi semua kata kunci, semuanya terpilih di awal.
- Jika semua pilihan dihapus, aplikasi menampilkan peringatan lalu berhenti (`st.stop()`), sehingga tidak error.
- `df[["Tanggal"] + pilihan]` mengambil kolom Tanggal dan kata kunci yang dipilih saja.

Coba hapus satu kata kunci di panel kiri, lalu periksa apakah tabel, grafik, dan laporan ikut berubah.

### Latihan 12. Satu fitur lanjutan (pilih satu)
Latihan ini tanpa contoh kode lengkap. Pilih **satu** fitur, kerjakan, lalu jelaskan di README bagian "Daftar Perubahan".

| No | Fitur | Petunjuk |
|---|---|---|
| 1 | **Rentang tanggal**: pengguna memilih tanggal awal dan akhir | `st.slider` dengan `min_value`, `max_value`, dan `value=(awal, akhir)` dari `df["Tanggal"]`, lalu saring `df` seperti Latihan 11 |
| 2 | **Unduh data CSV yang sudah dirapikan** | Tambahkan `st.download_button` di tab Data, dengan `data=df.to_csv(index=False)` |
| 3 | **Grafik interaktif** (bisa di-zoom dan diarahkan kursor) | Di tab baru, pakai `st.line_chart(df.set_index("Tanggal"))` |
| 4 | **Minat per provinsi**: baca file `geoMap.csv` (unduhan kotak *Minat menurut subwilayah* di Google Trends) | Baca dengan `pd.read_csv(..., skiprows=...)`, tampilkan 10 provinsi teratas dengan `st.bar_chart` di tab baru |
| 5 | **Penanda lonjakan**: tampilkan periode yang naik lebih dari 50% dari periode sebelumnya | `df[kata].pct_change()`, lalu tampilkan baris yang nilainya > 0.5 dalam tabel |
| 6 | **Membandingkan dua file** (misalnya tahun 2025 dan 2026) | Dua `st.file_uploader` atau dua pilihan file, tampilkan rata-rata keduanya berdampingan dengan `st.columns(2)` |
| 7 | Fitur lain usulan sendiri | Wajib disetujui dosen lebih dulu |

---

## G. Setelah Mengubah Kode

1. **Periksa di laptop** (jika memakai Cara 1): buka setiap tab, coba panel kiri, dan unduh ketiga file laporan.
2. **Unggah ke GitHub** file yang diubah: **Add file → Upload files**, seret file, lalu **Commit changes**. File lama dengan nama sama otomatis diganti. Jangan lupa folder `.streamlit` jika mengerjakan Latihan 4.
3. **Periksa aplikasi online** setelah sekitar 1 menit. Muat ulang halaman. Jika muncul kotak error merah, lihat bagian H.
4. **Catat perubahan** di README bagian "Daftar Perubahan" (nomor latihan dan apa yang diubah).

---

## H. Error yang Sering Muncul Saat Mengedit

Di Streamlit, error tampil sebagai **kotak merah** di halaman, berisi nama file dan nomor baris penyebabnya. Di aplikasi online, klik **Manage app** di kanan bawah untuk melihat log lengkap.

| Pesan error | Artinya | Cara memperbaiki |
|---|---|---|
| `IndentationError: unexpected indent` | Spasi di awal baris tidak sejajar | Samakan spasi dengan baris di atasnya. Gunakan spasi, bukan Tab |
| `SyntaxError: unterminated string literal` | Tanda kutip tidak berpasangan | Pastikan setiap `"` punya pasangan penutup |
| `SyntaxError: '(' was never closed` | Kurung tidak ditutup | Jumlah `(` dan `)` harus sama |
| `SyntaxError: invalid syntax. Perhaps you forgot a comma?` | Lupa koma di dalam list | Tambahkan koma, misalnya di antara warna di `WARNA` atau nama di `NAMA_TAB` |
| `IndexError: list index out of range` | Jumlah nama di `NAMA_TAB` lebih sedikit daripada tab yang dipakai, misalnya memakai `tabs[6]` tetapi `NAMA_TAB` masih 6 nama, atau ada nama tab yang terhapus | `NAMA_TAB` harus berisi 6 nama, ditambah satu nama untuk setiap tab baru (Latihan 10 Langkah 1) |
| `NameError: name 'gambar_pie' is not defined` | Fungsi dipakai sebelum dibuat, atau salah ketik nama | Pastikan Latihan 6 Langkah 1 sudah dikerjakan dan namanya sama persis |
| `KeyError: 'Rata-rata'` | Nama kolom salah ketik | Perhatikan huruf besar-kecil dan tanda hubung, lihat daftar kolom di Latihan 9 |
| `ValueError: '#12345' is not a valid value for color` | Kode warna salah | Kode hex harus `#` + 6 karakter (0–9, A–F) |
| `ValueError: 'Blue' is not a valid value for cmap` | Nama colormap salah | Perhatikan huruf besar-kecil: `"Blues"` |
| Tema warna (Latihan 4) tidak berubah | Nama folder atau file salah, atau aplikasi belum dijalankan ulang | Harus tepat `.streamlit/config.toml` di folder utama proyek. Di laptop, jalankan ulang aplikasi |
| Aplikasi online tidak berubah | File belum di-commit, atau halaman belum dimuat ulang | Pastikan sudah **Commit changes**, tunggu 1 menit, muat ulang halaman |

---

## I. Daftar Latihan dan Bukti yang Dikumpulkan

| No | Latihan | Level | Bagian | Bukti (tangkapan layar) |
|---|---|---|---|---|
| – | Memasang data sendiri | Wajib | C | Tab Ringkasan dengan kata kunci Anda |
| 1 | Nama aplikasi, kalimat pembuka, nama tab | 1 | D | Bagian atas halaman |
| 2 | Warna kata kunci | 1 | D | Tab Grafik Tren |
| 3 | Judul grafik dan dashboard | 1 | D | Tab Perbandingan dan Dashboard |
| 4 | Tema halaman dan warna peta panas | 1 | D | Halaman utama dan tab Per Bulan |
| 5 | Dashboard empat grafik | 2 | E | Gambar dashboard PNG |
| 6 | Diagram lingkaran | 2 | E | Tab Perbandingan |
| 7 | Gaya garis dan legenda | 2 | E | Tab Grafik Tren |
| 8 | Identitas di halaman dan laporan | 2 | E | Bagian atas halaman dan Pratinjau laporan |
| 9 | Kalimat temuan baru | 2 | E | Tab Ringkasan, bagian Temuan |
| 10 | Tab Tentang | 3 | F | Tab Tentang |
| 11 | Filter kata kunci | 3 | F | Panel kiri dengan satu kata kunci disembunyikan |
| 12 | Satu fitur lanjutan | 3 | F | Fitur saat dipakai |

---

## Lampiran: Referensi Warna

| Warna | Kode | Warna | Kode |
|---|---|---|---|
| Biru tua | `#2F5E93` | Merah | `#D64545` |
| Biru muda | `#4A90D9` | Oranye | `#E07B39` |
| Hijau | `#3A9E6F` | Kuning tua | `#D4A017` |
| Tosca | `#1A9E9E` | Ungu | `#7B4FA6` |
| Merah muda | `#B5487E` | Cokelat | `#8C6D1F` |
| Abu-abu | `#6B7280` | Hitam | `#222222` |

**Set warna siap pakai** (salin ke `WARNA = [...]`):
```python
# Cerah
WARNA = ["#4A90D9", "#F5A623", "#7ED321", "#D0021B", "#9013FE"]
# Lembut
WARNA = ["#8FB8DE", "#F4B183", "#A9D18E", "#E6A0C4", "#C9B79C"]
# Satu warna bertingkat (biru)
WARNA = ["#08306B", "#2171B5", "#4292C6", "#6BAED6", "#9ECAE1"]
```
Untuk mencari kode warna lain, ketik **"color picker"** di Google, pilih warnanya, lalu salin kode HEX-nya.

**Pilihan `cmap` untuk peta panas:** `Blues`, `Greens`, `Oranges`, `Purples`, `Reds`, `Greys`, `YlOrRd`, `YlGnBu`, `viridis`, `magma`.
