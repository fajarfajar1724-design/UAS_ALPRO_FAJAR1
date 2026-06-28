# ==============================================================================
# TUGAS UAS ALGORITMA PEMROGRAMAN II - UNIVERSITAS PAMULANG
# Nama   : Fajar Dian Taufani
# NIM    : 241011450186
# File   : src/model.py  (Komponen Pondasi OOP)
# Konsep : Class, Enkapsulasi, Pewarisan (Inheritance), Polimorfisme
# ==============================================================================

class MahasiswaTI:
    """
    BASE CLASS (Kelas Induk) untuk Mahasiswa Teknik Informatika.
    Menerapkan prinsip ENKAPSULASI dengan menyembunyikan atribut utama (__).
    Kelas ini tidak dapat diinstansiasi langsung; harus melalui kelas turunan.
    """
    def __init__(self, nim: str, nama: str, ipk: float,
                 gender: str = "Laki-laki", tanggal_lahir: str = "",
                 alamat: str = "", no_hp: str = ""):
        # ── Atribut Private (Enkapsulasi) ── double underscore = name mangling
        self.__nim           = nim
        self.__nama          = nama
        self.__jurusan       = "Teknik Informatika"   # terkunci untuk semua turunan
        self.__ipk           = float(ipk)
        self.__gender        = gender
        self.__tanggal_lahir = tanggal_lahir
        self.__alamat        = alamat
        self.__no_hp         = no_hp

    # ── GETTER (mengambil data dari atribut private) ──────────────────────────
    def get_nim(self)           -> str:   return self.__nim
    def get_nama(self)          -> str:   return self.__nama
    def get_jurusan(self)       -> str:   return self.__jurusan
    def get_ipk(self)           -> float: return self.__ipk
    def get_gender(self)        -> str:   return self.__gender
    def get_tanggal_lahir(self) -> str:   return self.__tanggal_lahir
    def get_alamat(self)        -> str:   return self.__alamat
    def get_no_hp(self)         -> str:   return self.__no_hp

    # ── SETTER (mengubah data melalui kontrol validasi) ───────────────────────
    def set_nama(self, nama_baru: str):
        if not nama_baru.strip():
            raise ValueError("Nama tidak boleh kosong")
        self.__nama = nama_baru.upper()

    def set_ipk(self, ipk_baru: float):
        ipk_baru = float(ipk_baru)
        if not (0.0 <= ipk_baru <= 4.0):
            raise ValueError("IPK harus berada di rentang 0.00 hingga 4.00")
        self.__ipk = ipk_baru

    def set_gender(self, gender_baru: str):
        if gender_baru not in ("Laki-laki", "Perempuan"):
            raise ValueError("Gender harus 'Laki-laki' atau 'Perempuan'")
        self.__gender = gender_baru

    def set_tanggal_lahir(self, tgl: str): self.__tanggal_lahir = tgl
    def set_alamat(self, alamat: str):     self.__alamat = alamat
    def set_no_hp(self, no_hp: str):       self.__no_hp = no_hp

    # ── METHOD POLIMORFISME (di-override oleh kelas turunan) ─────────────────
    def get_status_profil(self) -> str:
        """Method ini akan di-override oleh kelas turunan (Polimorfisme)."""
        return "Mahasiswa Teknik Informatika"

    def __repr__(self) -> str:
        return f"MahasiswaTI(nim={self.__nim}, nama={self.__nama}, ipk={self.__ipk})"


class MahasiswaPekerja(MahasiswaTI):
    """
    SUB CLASS (Kelas Turunan 1) — PEWARISAN dari MahasiswaTI.
    Merepresentasikan mahasiswa yang kuliah sambil bekerja.
    """
    def __init__(self, nim: str, nama: str, ipk: float, pekerjaan: str,
                 gender: str = "Laki-laki", tanggal_lahir: str = "",
                 alamat: str = "", no_hp: str = ""):
        # Memanggil constructor kelas induk (super().__init__)
        super().__init__(nim, nama, ipk, gender, tanggal_lahir, alamat, no_hp)
        self.pekerjaan = pekerjaan   # atribut eksklusif kelas ini

    # POLIMORFISME: override method induk dengan perilaku kelas turunan
    def get_status_profil(self) -> str:
        return f"Sambil Bekerja — {self.pekerjaan}"


class MahasiswaNonPekerja(MahasiswaTI):
    """
    SUB CLASS (Kelas Turunan 2) — PEWARISAN dari MahasiswaTI.
    Merepresentasikan mahasiswa yang fokus pada kegiatan akademik / non-kerja.
    """
    def __init__(self, nim: str, nama: str, ipk: float, fokus_kegiatan: str,
                 gender: str = "Laki-laki", tanggal_lahir: str = "",
                 alamat: str = "", no_hp: str = ""):
        super().__init__(nim, nama, ipk, gender, tanggal_lahir, alamat, no_hp)
        self.fokus_kegiatan = fokus_kegiatan   # atribut eksklusif kelas ini

    # POLIMORFISME: override method induk
    def get_status_profil(self) -> str:
        return f"Fokus Akademik — {self.fokus_kegiatan}"
