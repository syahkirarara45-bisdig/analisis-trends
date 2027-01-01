# Panduan Instalasi: Python, VS Code, dan Library (Windows dan Mac)

Panduan ini untuk yang **belum pernah menginstal Python** di laptop. Perkiraan waktu: 20–30 menit, tergantung kecepatan internet.

> Menginstal Python di laptop **tidak wajib**, karena aplikasi akhirnya dijalankan online di Streamlit. Namun sangat disarankan: Anda bisa mencoba setiap perubahan kode di laptop dulu, sehingga error lebih cepat terlihat sebelum diunggah ke GitHub.

**Pilih sesuai laptop Anda:**
- Laptop **Windows** → ikuti [Bagian A](#bagian-a-windows)
- Laptop **MacBook / iMac** → ikuti [Bagian B](#bagian-b-mac)

**Yang akan diinstal:**

| No | Program | Kegunaan | Wajib? |
|---|---|---|---|
| 1 | **Python** | Menjalankan program Python | Wajib |
| 2 | **VS Code** | Membuka dan mengedit kode, sekaligus menjalankan perintah lewat Terminal | Sangat disarankan |
| 3 | **Library** (pandas, matplotlib, streamlit, dan lain-lain) | Dipakai aplikasi untuk analisis, grafik, dan versi web | Wajib |

**Perbedaan perintah Windows dan Mac** (perintah lain sama):

| Keperluan | Windows | Mac |
|---|---|---|
| Membuka jendela perintah | **Command Prompt** (`cmd`) | **Terminal** |
| Menjalankan Python | `python` | `python3` |
| Menginstal library | `pip install ...` | `python3 -m pip install ...` |
| Melihat isi folder | `dir` | `ls` |
| Pemisah alamat folder | `\` (contoh `C:\Users\Ayu\Documents`) | `/` (contoh `/Users/ayu/Documents`) |
| Menghentikan program di Terminal | `Ctrl + C` | `Control + C` |

---

## Daftar Isi
**Bagian A. Windows**
- [A1. Cek Python](#a1-cek-apakah-python-sudah-terinstal) · [A2. Instal Python](#a2-menginstal-python) · [A3. Periksa hasil](#a3-memastikan-python-berhasil-terinstal) · [A4. Instal VS Code](#a4-menginstal-vs-code) · [A5. Buka folder proyek](#a5-membuka-folder-proyek-di-vs-code) · [A6. Instal library](#a6-menginstal-library) · [A7. Jalankan aplikasi](#a7-menjalankan-aplikasi) · [Masalah di Windows](#masalah-yang-sering-terjadi-di-windows)

**Bagian B. Mac**
- [B1. Cek Python](#b1-cek-apakah-python-sudah-terinstal) · [B2. Instal Python](#b2-menginstal-python) · [B3. Periksa hasil](#b3-memastikan-python-berhasil-terinstal) · [B4. Instal VS Code](#b4-menginstal-vs-code) · [B5. Buka folder proyek](#b5-membuka-folder-proyek-di-vs-code) · [B6. Instal library](#b6-menginstal-library) · [B7. Jalankan aplikasi](#b7-menjalankan-aplikasi) · [Masalah di Mac](#masalah-yang-sering-terjadi-di-mac)

[Daftar Periksa (Windows dan Mac)](#daftar-periksa)

---

# Bagian A. Windows

## A1. Cek Apakah Python Sudah Terinstal

1. Tekan tombol **Windows**, ketik `cmd`, lalu tekan **Enter**. Jendela hitam Command Prompt akan terbuka.
2. Ketik perintah ini, lalu tekan **Enter**:
   ```
   python --version
   ```
3. Lihat hasilnya:
   - Muncul `Python 3.12.x`, `3.13.x`, atau `3.14.x`: **Python sudah ada.** Lewati A2–A3, langsung ke [A4](#a4-menginstal-vs-code).
   - Muncul `'python' is not recognized...`, atau **Microsoft Store terbuka**: Python belum terinstal. Tutup Microsoft Store, lalu lanjut ke A2.
   - Muncul versi lama, misalnya `Python 3.8`: instal versi baru di A2.

## A2. Menginstal Python

**Mengunduh:**
1. Buka **https://www.python.org/downloads/windows/**
2. Di bagian **Stable Releases**, cari **Python 3.14** atau **3.13** yang paling atas.
3. Klik **Download Windows installer (64-bit)**. File seperti `python-3.14.x-amd64.exe` akan terunduh.

> Laptop dengan prosesor ARM (beberapa laptop Snapdragon) memilih **Windows installer (ARM64)**. Jika ragu, pilih 64-bit.

**Menginstal:**
1. Buka file installer yang terunduh (klik dua kali).
2. Di jendela pertama, **perhatikan dua kotak centang di bagian bawah**:
   - ✔ **Use admin privileges when installing py.exe**
   - ✔ **Add python.exe to PATH** ← **WAJIB DICENTANG**

   > Jika **Add python.exe to PATH** tidak dicentang, perintah `python` tidak dikenali di Command Prompt. Ini penyebab masalah paling sering.

3. Klik **Install Now**. Jika muncul pertanyaan "Do you want to allow this app to make changes to your device?", klik **Yes**.
4. Tunggu sampai muncul **Setup was successful**.
5. Jika ada tulisan **Disable path length limit**, klik tulisan itu (opsional, mencegah masalah nama folder yang panjang).
6. Klik **Close**.

> python.org juga menyediakan cara baru bernama **Python install manager**. Panduan ini memakai installer biasa (`.exe`) karena langkahnya paling sederhana. Keduanya menghasilkan Python yang sama.

## A3. Memastikan Python Berhasil Terinstal

1. **Tutup** Command Prompt yang lama, lalu **buka yang baru**. Command Prompt yang sudah terbuka sebelum instalasi belum mengenali Python.
2. Ketik `python --version`. Hasil yang benar: `Python 3.14.x` (atau versi yang Anda instal).
3. Ketik `pip --version`. Hasil yang benar: tulisan diawali `pip 25.x from ...`.

## A4. Menginstal VS Code

1. Buka **https://code.visualstudio.com** dan klik **Download for Windows**.
2. Buka file installer, pilih **I accept the agreement**, lalu **Next**.
3. Di halaman **Select Additional Tasks**, centang:
   - ✔ **Add "Open with Code" action to Windows Explorer file context menu**
   - ✔ **Add "Open with Code" action to Windows Explorer directory context menu**
   - ✔ **Add to PATH**
4. Klik **Next** → **Install** → **Finish**.

**Menambahkan ekstensi Python:**
1. Buka VS Code, lalu klik ikon **Extensions** di panel kiri (ikon empat kotak), atau tekan `Ctrl + Shift + X`.
2. Ketik **Python**, pilih **Python** dari **Microsoft**, lalu klik **Install**.

## A5. Membuka Folder Proyek di VS Code

1. **Ekstrak** file `trends_online.zip`: klik kanan → **Extract All...** → **Extract**. Jangan membuka file langsung dari dalam zip.
2. Di VS Code, klik **File → Open Folder...**
3. Pilih folder yang berisi `streamlit_app.py` dan `requirements.txt`. Jika ada folder `trends_online` di dalam `trends_online`, pilih yang **di dalam**.
4. Jika muncul pertanyaan **Do you trust the authors of the files in this folder?**, klik **Yes, I trust the authors**.
5. Buka Terminal: menu **Terminal → New Terminal**, atau tekan **`` Ctrl + ` ``** (tombol di bawah Esc). Terminal muncul di bagian bawah dan **otomatis berada di folder proyek**.

> Cara lain: klik kanan folder proyek di File Explorer → **Open with Code** (di Windows 11: **Show more options → Open with Code**).

## A6. Menginstal Library

Di Terminal VS Code, ketik:
```
pip install -r requirements.txt
```
Tunggu 2–5 menit sampai muncul `Successfully installed ...`. Langkah ini cukup **sekali** di setiap laptop.

Periksa hasilnya:
```
python -c "import pandas, matplotlib, streamlit; print('Library siap')"
```
Hasil yang benar: `Library siap`.

## A7. Menjalankan Aplikasi

| Versi | Perintah |
|---|---|
| Aplikasi web | `streamlit run streamlit_app.py` |

Versi web terbuka di browser pada alamat `http://localhost:8501`. Untuk menghentikannya, klik Terminal lalu tekan `Ctrl + C`.

Jika halaman aplikasi tampil lengkap dengan tabel dan grafik dari data contoh, **semua instalasi berhasil**.

## Masalah yang Sering Terjadi di Windows

| Gejala / pesan | Penyebab | Solusi |
|---|---|---|
| Mengetik `python` malah **membuka Microsoft Store** | Python belum terinstal, atau Windows memakai pintasan Store | Instal Python (A2). Jika sudah terinstal tetapi Store tetap terbuka: **Settings → Apps → Advanced app settings → App execution aliases**, lalu matikan **python.exe** dan **python3.exe** |
| `'python' is not recognized as an internal or external command` | **Add python.exe to PATH** tidak dicentang | Pakai `py` sebagai ganti `python` (misalnya `py -m streamlit run streamlit_app.py`). Atau jalankan ulang installer Python → **Modify** → Next → centang **Add Python to environment variables** → Install |
| `'pip' is not recognized...` | Sama seperti di atas | `py -m pip install -r requirements.txt` |
| `'streamlit' is not recognized...` | Folder program pip tidak ada di PATH | `python -m streamlit run streamlit_app.py` |
| `python --version` tetap error setelah instal | Command Prompt atau VS Code dibuka sebelum instalasi | Tutup semua, buka lagi. Jika masih, restart laptop |
| `Could not open requirements file` | Terminal tidak berada di folder proyek | Buka folder dengan **File → Open Folder** di VS Code, lalu buka Terminal baru |
| `ModuleNotFoundError: No module named 'pandas'` | Library belum terinstal, atau masuk ke Python lain | `python -m pip install -r requirements.txt` |
| VS Code menjalankan Python versi lain | Ada beberapa Python (misalnya Anaconda) | `Ctrl + Shift + P` → **Python: Select Interpreter** → pilih Python yang baru diinstal |
| Instalasi library berhenti di tengah | Internet lambat atau terputus | Ulangi `pip install -r requirements.txt`. Library yang sudah terpasang tidak diunduh ulang |

---

# Bagian B. Mac

## B1. Cek Apakah Python Sudah Terinstal

1. Tekan **Command + Spasi**, ketik `Terminal`, lalu tekan **Return**. Jendela Terminal akan terbuka.
2. Ketik perintah ini, lalu tekan **Return**:
   ```
   python3 --version
   ```
3. Lihat hasilnya:
   - Muncul `Python 3.12.x`, `3.13.x`, atau `3.14.x`: **Python sudah ada.** Lewati B2–B3, langsung ke [B4](#b4-menginstal-vs-code).
   - Muncul versi lama, misalnya `Python 3.9.6`: itu Python bawaan Apple yang sudah lama. **Instal versi baru di B2.**
   - Muncul jendela **"The python3 command requires the command line developer tools"**: klik **Cancel**, lalu instal Python dari python.org di B2.
   - Muncul `command not found: python3`: lanjut ke B2.

> Di Mac, selalu pakai **`python3`**, bukan `python`.

## B2. Menginstal Python

**Mengunduh:**
1. Buka **https://www.python.org/downloads/macos/**
2. Pada versi **Python 3.14** atau **3.13** yang paling atas, klik **Download macOS 64-bit universal2 installer**. File `.pkg` akan terunduh.

> Installer *universal2* berjalan di semua Mac, baik chip Apple (M1, M2, M3, M4) maupun Intel.

**Menginstal:**
1. Buka file `.pkg` dari folder **Downloads**.
2. Klik **Continue** di setiap halaman (Introduction, Read Me, License), lalu **Agree** untuk lisensi.
3. Klik **Install**. Masukkan **password Mac** Anda (password saat login), lalu **Install Software**.
4. Tunggu sampai muncul **The installation was completed successfully**, lalu klik **Close**. Jika ditanya apakah installer dipindahkan ke Trash, pilih **Move to Trash**.
5. Finder akan membuka folder **Applications → Python 3.x**. Klik dua kali **Install Certificates.command**. Jendela Terminal terbuka dan menjalankan perintah, tunggu sampai muncul `[Process completed]`, lalu tutup jendela itu.

   > Langkah sertifikat ini mencegah error saat Python mengunduh sesuatu dari internet.

## B3. Memastikan Python Berhasil Terinstal

1. **Tutup** Terminal yang lama (**Command + Q**), lalu **buka yang baru**.
2. Ketik `python3 --version`. Hasil yang benar: `Python 3.14.x` (atau versi yang Anda instal), **bukan** 3.9.
3. Ketik `python3 -m pip --version`. Hasil yang benar: tulisan diawali `pip 25.x from /Library/Frameworks/Python.framework/...`.

## B4. Menginstal VS Code

1. Buka **https://code.visualstudio.com** dan klik **Download for macOS**. File `.zip` akan terunduh.
2. Buka folder **Downloads**, klik dua kali file zip tersebut. Muncul aplikasi **Visual Studio Code**.
3. **Seret** aplikasi **Visual Studio Code** ke folder **Applications** di Finder.
   > Jangan menjalankan VS Code langsung dari folder Downloads.
4. Buka VS Code dari **Applications** atau **Launchpad**. Jika muncul peringatan *"Visual Studio Code" is an app downloaded from the Internet*, klik **Open**.
5. (Opsional) Agar VS Code bisa dibuka dari Terminal: di VS Code tekan **Command + Shift + P**, ketik **Shell Command: Install 'code' command in PATH**, lalu tekan **Return**.

**Menambahkan ekstensi Python:**
1. Klik ikon **Extensions** di panel kiri (ikon empat kotak), atau tekan **Command + Shift + X**.
2. Ketik **Python**, pilih **Python** dari **Microsoft**, lalu klik **Install**.

## B5. Membuka Folder Proyek di VS Code

1. **Ekstrak** file `trends_online.zip`: klik dua kali file zip di Finder. Folder `trends_online` akan muncul di tempat yang sama.
2. Di VS Code, klik **File → Open Folder...**
3. Pilih folder yang berisi `streamlit_app.py` dan `requirements.txt`, lalu klik **Open**.
4. Jika muncul pertanyaan **Do you trust the authors of the files in this folder?**, klik **Yes, I trust the authors**.
5. Jika macOS bertanya apakah VS Code boleh mengakses folder **Documents**, **Desktop**, atau **Downloads**, klik **Allow**.
6. Buka Terminal: menu **Terminal → New Terminal**, atau tekan **`` Control + ` ``** (tombol di kiri angka 1). Terminal muncul di bagian bawah dan **otomatis berada di folder proyek**.

> Cara lain tanpa VS Code: buka aplikasi Terminal, ketik `cd ` (dengan spasi), lalu **seret folder proyek dari Finder ke jendela Terminal**, dan tekan **Return**. Alamat folder terisi otomatis.

## B6. Menginstal Library

Di Terminal VS Code, ketik:
```
python3 -m pip install -r requirements.txt
```
Tunggu 2–5 menit sampai muncul `Successfully installed ...`. Langkah ini cukup **sekali** di setiap laptop.

Periksa hasilnya:
```
python3 -c "import pandas, matplotlib, streamlit; print('Library siap')"
```
Hasil yang benar: `Library siap`.

## B7. Menjalankan Aplikasi

| Versi | Perintah |
|---|---|
| Aplikasi web | `python3 -m streamlit run streamlit_app.py` |

Versi web terbuka di browser pada alamat `http://localhost:8501`. Untuk menghentikannya, klik Terminal lalu tekan `Control + C`.

Jika halaman aplikasi tampil lengkap dengan tabel dan grafik dari data contoh, **semua instalasi berhasil**.


## Masalah yang Sering Terjadi di Mac

| Gejala / pesan | Penyebab | Solusi |
|---|---|---|
| `zsh: command not found: python` | Di Mac perintahnya `python3` | Ganti `python` dengan `python3` di semua perintah |
| `python3 --version` masih `3.9.x` setelah instal | Terminal belum dibuka ulang, atau yang terpanggil Python bawaan Apple | Tutup Terminal dengan **Command + Q**, buka lagi. Jika masih, buka **Applications → Python 3.x → Update Shell Profile.command**, lalu buka Terminal baru |
| `zsh: command not found: pip` atau `pip3` | pip dipanggil tanpa Python | Selalu pakai `python3 -m pip install ...` |
| `zsh: command not found: streamlit` | Folder program pip tidak ada di PATH | `python3 -m streamlit run streamlit_app.py` |
| `error: externally-managed-environment` | Python yang terpakai adalah Python dari Homebrew, bukan dari python.org | Instal Python dari python.org (B2), atau di VS Code pilih Python dari python.org: **Command + Shift + P → Python: Select Interpreter** |
| `SSL: CERTIFICATE_VERIFY_FAILED` | Sertifikat belum dipasang | Jalankan **Applications → Python 3.x → Install Certificates.command** |
| `Could not open requirements file` | Terminal tidak berada di folder proyek | Buka folder dengan **File → Open Folder** di VS Code, lalu buka Terminal baru |
| `ModuleNotFoundError: No module named 'pandas'` | Library masuk ke Python lain | `python3 -m pip install -r requirements.txt`, lalu jalankan dengan `python3` yang sama |
| VS Code minta akses folder berulang kali | Izin folder belum diberikan | **System Settings → Privacy & Security → Files and Folders → Visual Studio Code**, aktifkan folder yang dipakai |

---

## Daftar Periksa

Sebelum mulai mengerjakan tugas, pastikan semua sudah dicentang:

| No | Pemeriksaan | Windows | Mac |
|---|---|---|---|
| 1 | Versi Python 3.12 atau lebih baru | `python --version` | `python3 --version` |
| 2 | pip berfungsi | `pip --version` | `python3 -m pip --version` |
| 3 | VS Code terinstal dan ekstensi **Python** terpasang | ✔ | ✔ |
| 4 | Folder `trends_online` sudah diekstrak dan dibuka di VS Code | ✔ | ✔ |
| 5 | Library terinstal tanpa error | `pip install -r requirements.txt` | `python3 -m pip install -r requirements.txt` |
| 6 | Aplikasi terbuka di browser | `streamlit run streamlit_app.py` | `python3 -m streamlit run streamlit_app.py` |

Langkah berikutnya:
- Mengubah kode: buka **`PANDUAN_MODIFIKASI.md`**.
- Membuat versi online: buka **`PANDUAN_ONLINE.md`**.
