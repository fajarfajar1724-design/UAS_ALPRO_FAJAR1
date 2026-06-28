# ==============================================================================
# TUGAS UAS ALGORITMA PEMROGRAMAN II - UNIVERSITAS PAMULANG
# Nama   : Fajar Dian Taufani
# NIM    : 241011450186
# File   : src/algoritma.py  (Komponen Algoritma Sorting & Searching)
# ==============================================================================

import time

# ──────────────────────────────────────────────────────────────────────────────
# HELPER: mengambil nilai kunci dari objek MahasiswaTI
# ──────────────────────────────────────────────────────────────────────────────
def _get_val(mhs, key: str):
    """Fungsi bantu ekstraksi nilai kunci dari objek mahasiswa."""
    if key == "NIM":    return mhs.get_nim()
    if key == "IPK":    return mhs.get_ipk()
    if key == "Nama":   return mhs.get_nama()
    return mhs.get_nim()


# ==============================================================================
# ALGORITMA PENGURUTAN (SORTING)  — minimal 2 wajib dari: Bubble, Selection,
#   Insertion, Merge, Shell
# Semua mengembalikan tuple (list_terurut, waktu_detik)
# ==============================================================================

def bubble_sort(daftar_mhs: list, key: str = "NIM", reverse: bool = False) -> tuple:
    """
    BUBBLE SORT — membandingkan pasangan elemen bersebelahan, swap jika perlu.
    Time Complexity : O(n²) best O(n) dengan optimasi early-exit
    Space Complexity: O(1)
    """
    arr = list(daftar_mhs)          # salinan; data asli tidak diubah
    n   = len(arr)
    t0  = time.perf_counter()

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            v1 = _get_val(arr[j],   key)
            v2 = _get_val(arr[j+1], key)
            if (not reverse and v1 > v2) or (reverse and v1 < v2):
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:             # early-exit jika sudah terurut
            break

    return arr, time.perf_counter() - t0


def selection_sort(daftar_mhs: list, key: str = "NIM", reverse: bool = False) -> tuple:
    """
    SELECTION SORT — setiap iterasi memilih nilai min/max lalu taruh di posisi i.
    Time Complexity : O(n²) — tidak ada early-exit
    Space Complexity: O(1)
    """
    arr = list(daftar_mhs)
    n   = len(arr)
    t0  = time.perf_counter()

    for i in range(n):
        target = i
        for j in range(i + 1, n):
            vj = _get_val(arr[j],      key)
            vt = _get_val(arr[target], key)
            if (not reverse and vj < vt) or (reverse and vj > vt):
                target = j
        arr[i], arr[target] = arr[target], arr[i]

    return arr, time.perf_counter() - t0


def insertion_sort(daftar_mhs: list, key: str = "NIM", reverse: bool = False) -> tuple:
    """
    INSERTION SORT — menyisipkan setiap elemen ke posisi yang tepat di sub-array kiri.
    Time Complexity : O(n²) worst, O(n) best (sudah terurut)
    Space Complexity: O(1) — in-place
    """
    arr = list(daftar_mhs)
    n   = len(arr)
    t0  = time.perf_counter()

    for i in range(1, n):
        kunci = arr[i]
        vk    = _get_val(kunci, key)
        j     = i - 1
        while j >= 0 and (
            (not reverse and _get_val(arr[j], key) > vk) or
            (    reverse and _get_val(arr[j], key) < vk)
        ):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = kunci

    return arr, time.perf_counter() - t0


def merge_sort(daftar_mhs: list, key: str = "NIM", reverse: bool = False) -> tuple:
    """
    MERGE SORT — algoritma divide-and-conquer; bagi, urutkan rekursif, gabung.
    Time Complexity : O(n log n) — semua kasus
    Space Complexity: O(n) — membutuhkan array bantu
    """
    t0 = time.perf_counter()

    def _merge(arr: list) -> list:
        if len(arr) <= 1:
            return arr
        mid   = len(arr) // 2
        left  = _merge(arr[:mid])
        right = _merge(arr[mid:])
        return _gabung(left, right)

    def _gabung(left: list, right: list) -> list:
        result, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            vl = _get_val(left[i],  key)
            vr = _get_val(right[j], key)
            if (not reverse and vl <= vr) or (reverse and vl >= vr):
                result.append(left[i]);  i += 1
            else:
                result.append(right[j]); j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    arr = _merge(list(daftar_mhs))
    return arr, time.perf_counter() - t0


def shell_sort(daftar_mhs: list, key: str = "NIM", reverse: bool = False) -> tuple:
    """
    SHELL SORT — perbaikan insertion sort dengan gap yang semakin mengecil (Knuth's gap).
    Time Complexity : O(n log² n) rata-rata
    Space Complexity: O(1)
    """
    arr = list(daftar_mhs)
    n   = len(arr)
    t0  = time.perf_counter()

    gap = 1
    while gap < n // 3:             # Knuth's sequence: 1, 4, 13, 40, ...
        gap = gap * 3 + 1

    while gap >= 1:
        for i in range(gap, n):
            tmp = arr[i]
            vtmp = _get_val(tmp, key)
            j = i
            while j >= gap and (
                (not reverse and _get_val(arr[j - gap], key) > vtmp) or
                (    reverse and _get_val(arr[j - gap], key) < vtmp)
            ):
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = tmp
        gap //= 3

    return arr, time.perf_counter() - t0


# ==============================================================================
# ALGORITMA PENCARIAN (SEARCHING)
# ==============================================================================

def linear_search(daftar_mhs: list, kata_kunci: str) -> list:
    """
    LINEAR SEARCH / SEQUENTIAL SEARCH — menelusuri satu per satu dari awal.
    Mencari kecocokan di NIM atau Nama (case-insensitive, partial match).
    Time Complexity : O(n)
    Space Complexity: O(k) — k = jumlah hasil
    """
    kunci = kata_kunci.lower().strip()
    return [
        m for m in daftar_mhs
        if kunci in m.get_nim().lower() or kunci in m.get_nama().lower()
    ]


# Alias eksplisit agar tiga nama pencarian terlihat jelas di laporan dosen
sequential_search = linear_search   # Sequential Search = Linear Search (sinonim akademis)


def binary_search(daftar_mhs: list, nim_kunci: str) -> list:
    """
    BINARY SEARCH — pencarian bagi-dua pada data yang sudah terurut berdasarkan NIM.
    Syarat: data HARUS terurut → fungsi ini melakukan sort internal terlebih dahulu.
    Time Complexity : O(log n)  [sort internal O(n²) — dapat diabaikan untuk konteks ini]
    Space Complexity: O(1)
    """
    arr_terurut, _ = selection_sort(daftar_mhs, key="NIM", reverse=False)
    low, high = 0, len(arr_terurut) - 1

    while low <= high:
        mid     = (low + high) // 2
        mid_nim = arr_terurut[mid].get_nim()
        if mid_nim == nim_kunci:
            return [arr_terurut[mid]]
        elif mid_nim < nim_kunci:
            low = mid + 1
        else:
            high = mid - 1

    return []


# ==============================================================================
# TIME COMPLEXITY REFERENCE  (untuk ditampilkan ke UI)
# ==============================================================================
TIME_COMPLEXITY = {
    "Bubble Sort":     {"best": "O(n)",      "avg": "O(n²)",       "worst": "O(n²)",      "space": "O(1)"},
    "Selection Sort":  {"best": "O(n²)",     "avg": "O(n²)",       "worst": "O(n²)",      "space": "O(1)"},
    "Insertion Sort":  {"best": "O(n)",      "avg": "O(n²)",       "worst": "O(n²)",      "space": "O(1)"},
    "Merge Sort":      {"best": "O(n log n)","avg": "O(n log n)",  "worst": "O(n log n)", "space": "O(n)"},
    "Shell Sort":      {"best": "O(n log n)","avg": "O(n log² n)", "worst": "O(n²)",      "space": "O(1)"},
    "Linear Search":   {"best": "O(1)",      "avg": "O(n)",        "worst": "O(n)",       "space": "O(1)"},
    "Binary Search":   {"best": "O(1)",      "avg": "O(log n)",    "worst": "O(log n)",   "space": "O(1)"},
}
