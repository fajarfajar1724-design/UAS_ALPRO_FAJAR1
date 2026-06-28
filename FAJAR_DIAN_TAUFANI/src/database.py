# ==============================================================================
# TUGAS UAS ALGORITMA PEMROGRAMAN II - UNIVERSITAS PAMULANG
# Nama   : Fajar Dian Taufani
# NIM    : 241011450186
# File   : src/database.py  (Komponen File I/O & Exception Handling)
# Konsep : File I/O, Try-Except, Exception, fungsi modular
# ==============================================================================

import os
import csv
from src.model import MahasiswaPekerja, MahasiswaNonPekerja, MahasiswaTI

# Path absolut — bekerja di lokal maupun Streamlit Cloud
_BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILE_PATH  = os.path.join(_BASE_DIR, "data", "data_kelas_recs.csv")

# Kolom CSV yang digunakan (urutan harus konsisten)
_HEADER = ["NIM", "Nama", "IPK", "Tipe", "Detail",
           "Gender", "TanggalLahir", "Alamat", "NoHP"]


def muat_data() -> list:
    """
    FILE I/O READ — membaca file CSV dan mengubahnya menjadi list objek MahasiswaTI.
    Menerapkan TRY-EXCEPT untuk berbagai kondisi error file system.

    Returns:
        list[MahasiswaTI]: daftar objek mahasiswa yang telah dimuat.
    """
    daftar_mahasiswa = []

    try:
        if not os.path.exists(FILE_PATH):
            # Buat folder + file kosong jika belum ada (mkdir aman dengan exist_ok)
            os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)
            with open(FILE_PATH, mode='w', newline='', encoding='utf-8') as f:
                csv.writer(f).writerow(_HEADER)
            return daftar_mahasiswa

        with open(FILE_PATH, mode='r', newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for baris in reader:
                if not baris.get("NIM"):
                    continue   # lewati baris kosong

                nim    = baris.get("NIM",          "").strip()
                nama   = baris.get("Nama",         "").strip()
                tipe   = baris.get("Tipe",         "Non-Pekerja").strip()
                detail = baris.get("Detail",       "Reguler").strip()
                gender = baris.get("Gender",       "Laki-laki").strip()
                tgl    = baris.get("TanggalLahir", "").strip()
                alamat = baris.get("Alamat",       "").strip()
                no_hp  = baris.get("NoHP",         "").strip()

                # Konversi IPK — tangani nilai korup/kosong
                try:
                    ipk = float(baris.get("IPK", 0))
                except ValueError:
                    ipk = 0.0

                # Polimorfisme: buat objek yang sesuai tipenya
                if tipe == "Pekerja":
                    mhs = MahasiswaPekerja(nim, nama, ipk, detail,
                                           gender, tgl, alamat, no_hp)
                else:
                    mhs = MahasiswaNonPekerja(nim, nama, ipk, detail,
                                              gender, tgl, alamat, no_hp)
                daftar_mahasiswa.append(mhs)

    except FileNotFoundError:
        # Exception spesifik: folder data hilang
        print("[database.py] FileNotFoundError: folder 'data' tidak ditemukan.")
    except PermissionError:
        # Exception spesifik: tidak punya akses baca
        print("[database.py] PermissionError: tidak dapat membaca file CSV.")
    except Exception as e:
        # Exception umum: tangkap error yang tidak terduga
        print(f"[database.py] Error tidak terduga saat muat_data: {e}")

    return daftar_mahasiswa


def simpan_data(daftar_mahasiswa: list) -> bool:
    """
    FILE I/O WRITE — menyimpan ulang seluruh list objek mahasiswa ke file CSV.
    Menggunakan mode 'w' (overwrite) agar data selalu sinkron.

    Args:
        daftar_mahasiswa (list): list objek MahasiswaTI yang akan disimpan.
    Returns:
        bool: True jika berhasil, False jika gagal.
    """
    try:
        os.makedirs(os.path.dirname(FILE_PATH), exist_ok=True)

        with open(FILE_PATH, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=_HEADER)
            writer.writeheader()

            for mhs in daftar_mahasiswa:
                tipe   = "Pekerja" if isinstance(mhs, MahasiswaPekerja) else "Non-Pekerja"
                detail = mhs.pekerjaan if tipe == "Pekerja" else mhs.fokus_kegiatan

                writer.writerow({
                    "NIM":          mhs.get_nim(),
                    "Nama":         mhs.get_nama(),
                    "IPK":          mhs.get_ipk(),
                    "Tipe":         tipe,
                    "Detail":       detail,
                    "Gender":       mhs.get_gender(),
                    "TanggalLahir": mhs.get_tanggal_lahir(),
                    "Alamat":       mhs.get_alamat(),
                    "NoHP":         mhs.get_no_hp(),
                })
        return True

    except PermissionError:
        print("[database.py] PermissionError: tidak dapat menulis ke file CSV.")
        return False
    except Exception as e:
        print(f"[database.py] Error tidak terduga saat simpan_data: {e}")
        return False
