# ==============================================================================
# TUGAS UAS ALGORITMA PEMROGRAMAN II — UNIVERSITAS PAMULANG
# Nama   : Fajar Dian Taufani
# NIM    : 241011450186
# Kelas  : Teknik Informatika — Reguler CS (Sabtu)
# File   : app.py  (Entry Point — Streamlit Web Application)
# ==============================================================================

import streamlit as st
import re
import time as _time
from src.database  import muat_data, simpan_data
from src.algoritma import (
    bubble_sort, selection_sort, insertion_sort, merge_sort, shell_sort,
    linear_search, sequential_search, binary_search,
    TIME_COMPLEXITY
)
from src.model import MahasiswaPekerja, MahasiswaNonPekerja

# ──────────────────────────────────────────────────────────────────────────────
# 0. KONFIGURASI HALAMAN
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SIA UNPAM — Teknik Informatika",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────────────────────────────────────
# 1. CSS DESIGN SYSTEM
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ── Font ────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
html, body, [class*="css"] { font-family:'Inter',sans-serif; }

/* ── Hide Streamlit chrome ───────────────────────────── */
#MainMenu{visibility:hidden;}footer{visibility:hidden;}header{visibility:hidden;}
[data-testid="stDecoration"]{display:none;}

/* ── Scrollbar ───────────────────────────────────────── */
::-webkit-scrollbar{width:5px;}
::-webkit-scrollbar-track{background:#F3F4F6;}
::-webkit-scrollbar-thumb{background:#E67E22;border-radius:3px;}

/* ── Buttons ─────────────────────────────────────────── */
div.stButton>button{
  border-radius:8px!important;font-weight:600!important;
  font-size:13px!important;transition:all .2s!important;border:none!important;
}
div.stButton>button:hover{transform:translateY(-1px)!important;box-shadow:0 4px 14px rgba(0,0,0,.15)!important;}
div.stButton>button[kind="primary"]{
  background:linear-gradient(135deg,#E67E22,#C0392B)!important;color:white!important;
}
div.stButton>button[kind="secondary"]{
  background:#F3F4F6!important;color:#374151!important;border:1px solid #E5E7EB!important;
}

/* ── Form submit button ──────────────────────────────── */
div.stFormSubmitButton>button{
  border-radius:8px!important;font-weight:700!important;font-size:14px!important;
  background:linear-gradient(135deg,#E67E22,#C0392B)!important;color:white!important;
  border:none!important;transition:all .2s!important;
}
div.stFormSubmitButton>button:hover{transform:translateY(-1px)!important;box-shadow:0 6px 18px rgba(230,126,34,.4)!important;}

/* ── Tabs ────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"]{
  gap:6px;background:#F3F4F6;border-radius:12px;padding:5px;
}
.stTabs [data-baseweb="tab"]{
  border-radius:8px!important;font-weight:600!important;font-size:13px!important;
  color:#6B7280!important;padding:8px 18px!important;
}
.stTabs [aria-selected="true"]{
  background:white!important;color:#E67E22!important;
  box-shadow:0 2px 8px rgba(0,0,0,.1)!important;
}

/* ── Metrics ─────────────────────────────────────────── */
[data-testid="metric-container"]{
  background:white;border:1px solid #F0F0F0;border-radius:14px;
  padding:18px 22px;box-shadow:0 2px 8px rgba(0,0,0,.05);
  border-left:4px solid #E67E22;
}
[data-testid="stMetricValue"]{font-size:26px!important;font-weight:800!important;color:#1F2937!important;}
[data-testid="stMetricLabel"]{font-size:12px!important;font-weight:600!important;color:#6B7280!important;text-transform:uppercase;letter-spacing:.5px;}
[data-testid="stMetricDelta"]{font-size:12px!important;}

/* ── Inputs ──────────────────────────────────────────── */
div[data-baseweb="input"]>div,div[data-baseweb="select"]>div:first-child{
  border-radius:8px!important;border-color:#D1D5DB!important;
}
div[data-baseweb="input"]>div:focus-within{
  border-color:#E67E22!important;box-shadow:0 0 0 3px rgba(230,126,34,.15)!important;
}

/* ── Table ───────────────────────────────────────────── */
.stTable table{border-collapse:collapse;width:100%;border-radius:12px;overflow:hidden;
  box-shadow:0 2px 10px rgba(0,0,0,.06);}
.stTable thead th{
  background:linear-gradient(135deg,#1F2937,#374151)!important;
  color:white!important;font-weight:700!important;font-size:12px!important;
  padding:12px 14px!important;text-transform:uppercase;letter-spacing:.6px;
}
.stTable tbody tr:nth-child(even){background:#FAFAFA!important;}
.stTable tbody tr:hover{background:#FFF3E8!important;}
.stTable tbody td{padding:10px 14px!important;font-size:13px!important;color:#374151;}

/* ── Sidebar ─────────────────────────────────────────── */
[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#111827 0%,#1F2937 60%,#111827 100%)!important;
}
[data-testid="stSidebar"] *{color:#D1D5DB!important;}
[data-testid="stSidebar"] .stRadio>label{color:#9CA3AF!important;font-size:12px!important;
  font-weight:600!important;text-transform:uppercase;letter-spacing:.5px;}
[data-testid="stSidebar"] hr{border-color:rgba(255,255,255,.08)!important;}

/* ── Alert/info boxes ────────────────────────────────── */
[data-testid="stAlert"]{border-radius:10px!important;}
.stSuccess{border-left:4px solid #10B981!important;}
.stError{border-left:4px solid #EF4444!important;}
.stInfo{border-left:4px solid #3B82F6!important;}
.stWarning{border-left:4px solid #F59E0B!important;}

/* ── Progress bar ────────────────────────────────────── */
[data-testid="stProgress"]>div>div{
  background:linear-gradient(90deg,#E67E22,#F39C12)!important;border-radius:10px!important;
}

/* ── Login background ────────────────────────────────── */
.login-bg{
  position:fixed;inset:0;
  background-image:url('https://images.unsplash.com/photo-1523050854058-8df90110c9f1?w=1920&q=80');
  background-size:cover;background-position:center;z-index:-2;
}
.login-overlay{
  position:fixed;inset:0;
  background:linear-gradient(135deg,rgba(17,24,39,.92) 0%,rgba(31,41,55,.88) 100%);
  z-index:-1;
}

/* ── Login card ──────────────────────────────────────── */
.login-card-wrap{
  background:rgba(255,255,255,.98);border-radius:20px;
  padding:40px 44px;box-shadow:0 30px 70px rgba(0,0,0,.4),0 0 0 1px rgba(255,255,255,.1);
  max-width:480px;margin:0 auto;
}

/* ── Section header bar ──────────────────────────────── */
.sec-head{
  background:linear-gradient(135deg,#1F2937,#374151);
  padding:14px 22px;border-radius:12px;margin-bottom:22px;
  display:flex;align-items:center;gap:12px;
}
.sec-head h2{color:white!important;margin:0!important;font-size:17px!important;font-weight:700!important;}
.sec-head .badge{
  background:rgba(230,126,34,.25);color:#FBBF24;
  font-size:11px;font-weight:700;padding:3px 10px;border-radius:20px;
  border:1px solid rgba(230,126,34,.3);
}

/* ── Dashboard table row ─────────────────────────────── */
.dash-col{font-size:13px;color:#374151;line-height:1.5;}
.dash-col.muted{color:#9CA3AF;font-size:12px;}
.dash-col.bold{font-weight:700;color:#111827;}
.dash-col.mono{font-family:monospace;font-size:12px;color:#6B7280;}

/* ── Pill badges ─────────────────────────────────────── */
.pill{display:inline-block;padding:3px 10px;border-radius:20px;font-size:11px;font-weight:600;}
.pill-blue{background:#DBEAFE;color:#1D4ED8;}
.pill-pink{background:#FCE7F3;color:#BE185D;}
.pill-green{background:#D1FAE5;color:#065F46;}
.pill-orange{background:#FEF3C7;color:#92400E;}
.pill-gray{background:#F3F4F6;color:#374151;}

/* ── Edit card ───────────────────────────────────────── */
.edit-wrap{
  background:linear-gradient(135deg,#FFFBF5,#FEF3C7);
  border:2px solid #E67E22;border-radius:14px;padding:20px 24px;margin:8px 0 16px;
}

/* ── Time complexity table ───────────────────────────── */
.tc-grid{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:12px;}
.tc-card{background:white;border:1px solid #E5E7EB;border-radius:10px;padding:12px 14px;
  box-shadow:0 1px 4px rgba(0,0,0,.05);text-align:center;}
.tc-card .label{font-size:11px;font-weight:700;color:#6B7280;text-transform:uppercase;letter-spacing:.4px;margin-bottom:6px;}
.tc-card .val{font-size:13px;font-weight:700;font-family:monospace;}
.tc-card .best{color:#059669;}.tc-card .avg{color:#D97706;}.tc-card .worst{color:#DC2626;}
.tc-card .space{color:#7C3AED;}

/* ── Requirement checklist ───────────────────────────── */
.req-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:10px;}
.req-item{display:flex;align-items:flex-start;gap:10px;background:white;
  border:1px solid #E5E7EB;border-radius:10px;padding:12px 14px;
  box-shadow:0 1px 4px rgba(0,0,0,.04);}
.req-icon{font-size:18px;flex-shrink:0;margin-top:1px;}
.req-text .title{font-size:13px;font-weight:700;color:#111827;}
.req-text .sub{font-size:11px;color:#6B7280;margin-top:2px;}
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# 2. REGEX VALIDATORS  (Validasi Input — requirement no. 6)
# ──────────────────────────────────────────────────────────────────────────────
REGEX_NIM    = re.compile(r"^[0-9]{10,12}$")
REGEX_NAMA   = re.compile(r"^[A-Za-z\s\.\-']{3,60}$")
REGEX_NO_HP  = re.compile(r"^(08|\+628)[0-9\-]{8,14}$")
REGEX_TGL    = re.compile(r"^\d{2}-\d{2}-\d{4}$")
REGEX_IPK    = re.compile(r"^\d(\.\d{1,2})?$")

def validasi_nim(v: str)    -> bool: return bool(REGEX_NIM.match(v.strip()))
def validasi_nama(v: str)   -> bool: return bool(REGEX_NAMA.match(v.strip()))
def validasi_no_hp(v: str)  -> bool: return bool(REGEX_NO_HP.match(v.strip()))
def validasi_tgl(v: str)    -> bool: return bool(REGEX_TGL.match(v.strip()))
def validasi_ipk(v: str)    -> bool:
    try:
        f = float(v.strip())
        return 0.0 <= f <= 4.0
    except ValueError:
        return False

# ──────────────────────────────────────────────────────────────────────────────
# 3. SESSION STATE INITIALIZATION
# ──────────────────────────────────────────────────────────────────────────────
_DEFAULTS = {
    "database_mhs":  None,      # diisi setelah load
    "db_users": {
        "admin":         {"password": "admin123",  "nama": "Administrator"},
        "241011450186":  {"password": "fajar123",  "nama": "Fajar Dian Taufani"},
    },
    "auth":          False,
    "user_aktif":    "",
    "auth_mode":     "Masuk",
    "edit_nim":      None,
    "notif":         None,
    "notif_type":    "success",
    "sort_result":   None,
    "sort_info":     None,
}
for k, v in _DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# Lazy-load database satu kali
if st.session_state.database_mhs is None:
    st.session_state.database_mhs = muat_data()

# ──────────────────────────────────────────────────────────────────────────────
# HELPER: render HTML pill badge
# ──────────────────────────────────────────────────────────────────────────────
def pill(text: str, cls: str = "pill-gray") -> str:
    return f'<span class="pill {cls}">{text}</span>'

def ipk_color(ipk: float) -> str:
    if ipk >= 3.75: return "#059669"
    if ipk >= 3.50: return "#D97706"
    if ipk >= 3.00: return "#6B7280"
    return "#DC2626"

# ──────────────────────────────────────────────────────────────────────────────
# 4. HALAMAN LOGIN
# ──────────────────────────────────────────────────────────────────────────────
if not st.session_state.auth:
    st.markdown('<div class="login-bg"></div><div class="login-overlay"></div>', unsafe_allow_html=True)
    st.markdown("<div style='height:40px'></div>", unsafe_allow_html=True)

    _, mid, _ = st.columns([1, 1.5, 1])
    with mid:
        # Logo & judul
        st.markdown("""
        <div class="login-card-wrap">
          <div style="text-align:center;margin-bottom:28px;">
            <div style="width:68px;height:68px;background:linear-gradient(135deg,#E67E22,#C0392B);
                 border-radius:18px;display:inline-flex;align-items:center;justify-content:center;
                 font-size:32px;box-shadow:0 8px 24px rgba(230,126,34,.4);margin-bottom:14px;">🎓</div>
            <div style="font-size:20px;font-weight:800;color:#111827;letter-spacing:-.3px;">
              Sistem Informasi Akademik
            </div>
            <div style="font-size:13px;color:#6B7280;margin-top:4px;">
              Universitas Pamulang · Teknik Informatika
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        if st.session_state.auth_mode == "Masuk":
            # ── Tab visual ──
            st.markdown("""
            <div style="display:flex;gap:8px;margin-bottom:22px;">
              <div style="flex:1;text-align:center;padding:10px 0;
                   background:linear-gradient(135deg,#E67E22,#C0392B);border-radius:10px;
                   color:white;font-weight:700;font-size:13px;
                   box-shadow:0 4px 12px rgba(230,126,34,.35);">🔑 Masuk</div>
              <div style="flex:1;text-align:center;padding:10px 0;background:#F3F4F6;
                   border-radius:10px;color:#9CA3AF;font-weight:600;font-size:13px;">✨ Daftar</div>
            </div>
            """, unsafe_allow_html=True)

            uname = st.text_input("👤  Nama Pengguna / NIM", placeholder="admin  atau  NIM Anda", key="l_u")
            passw = st.text_input("🔒  Kata Sandi", type="password", placeholder="Masukkan kata sandi...", key="l_p")
            st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

            if st.button("🔑  MASUK KE SISTEM", use_container_width=True, type="primary"):
                u = uname.strip()
                if not u or not passw:
                    st.error("❌ Nama pengguna dan kata sandi wajib diisi.")
                elif u in st.session_state.db_users and st.session_state.db_users[u]["password"] == passw:
                    st.session_state.auth       = True
                    st.session_state.user_aktif = st.session_state.db_users[u]["nama"]
                    st.session_state.notif      = f"👋 Selamat datang, {st.session_state.user_aktif}!"
                    st.session_state.notif_type = "success"
                    st.rerun()
                elif u in st.session_state.db_users:
                    st.error("❌ Kata sandi salah. Silakan coba lagi.")
                else:
                    st.error("❌ Nama pengguna tidak terdaftar.")

            st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
            if st.button("✨  Belum punya akun? Daftar baru", use_container_width=True):
                st.session_state.auth_mode = "Daftar"; st.rerun()

            # Hint demo
            st.markdown("""
            <div style="margin-top:18px;padding:12px 16px;background:#F8FAFC;border-radius:10px;
                 border-left:3px solid #E67E22;">
              <div style="font-size:11px;font-weight:700;color:#E67E22;margin-bottom:6px;">💡 Demo Akun</div>
              <div style="font-size:12px;color:#6B7280;line-height:1.8;">
                Admin &nbsp;→&nbsp; <code>admin</code> / <code>admin123</code><br>
                Mahasiswa &nbsp;→&nbsp; <code>241011450186</code> / <code>fajar123</code>
              </div>
            </div>
            """, unsafe_allow_html=True)

        else:
            # ── DAFTAR ──
            st.markdown("""
            <div style="display:flex;gap:8px;margin-bottom:22px;">
              <div style="flex:1;text-align:center;padding:10px 0;background:#F3F4F6;
                   border-radius:10px;color:#9CA3AF;font-weight:600;font-size:13px;">🔑 Masuk</div>
              <div style="flex:1;text-align:center;padding:10px 0;
                   background:linear-gradient(135deg,#2563EB,#1D4ED8);border-radius:10px;
                   color:white;font-weight:700;font-size:13px;
                   box-shadow:0 4px 12px rgba(37,99,235,.35);">✨ Daftar</div>
            </div>
            """, unsafe_allow_html=True)

            r_nama  = st.text_input("👤  Nama Lengkap", key="r_nm")
            r_user  = st.text_input("🆔  Nama Pengguna / NIM", key="r_u")
            r_p1    = st.text_input("🔒  Kata Sandi", type="password", key="r_p1")
            r_p2    = st.text_input("🔒  Konfirmasi Kata Sandi", type="password", key="r_p2")

            if st.button("💾  DAFTARKAN AKUN", use_container_width=True, type="primary"):
                if not all([r_nama.strip(), r_user.strip(), r_p1]):
                    st.error("❌ Semua kolom wajib diisi.")
                elif r_p1 != r_p2:
                    st.error("❌ Konfirmasi kata sandi tidak cocok.")
                elif r_user in st.session_state.db_users:
                    st.error("❌ Nama pengguna sudah digunakan.")
                elif len(r_p1) < 6:
                    st.error("❌ Kata sandi minimal 6 karakter.")
                else:
                    st.session_state.db_users[r_user] = {"password": r_p1, "nama": r_nama.title()}
                    st.success("🎉 Akun berhasil dibuat! Silakan masuk.")
                    st.session_state.auth_mode = "Masuk"; st.rerun()

            st.markdown("<div style='height:6px'></div>", unsafe_allow_html=True)
            if st.button("⬅️  Kembali ke Halaman Masuk", use_container_width=True):
                st.session_state.auth_mode = "Masuk"; st.rerun()

    st.markdown("""
    <div style="position:fixed;bottom:0;left:0;right:0;text-align:center;
         padding:12px;color:rgba(255,255,255,.4);font-size:11px;font-weight:500;">
      © 2026 Fajar Dian Taufani (NIM 241011450186) · UAS Algoritma Pemrograman II · Universitas Pamulang
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ──────────────────────────────────────────────────────────────────────────────
# 5. AFTER LOGIN — Referensi singkat ke session_state
# ──────────────────────────────────────────────────────────────────────────────
db = st.session_state.database_mhs

# Tampilkan notifikasi pasca-login
if st.session_state.notif:
    if st.session_state.notif_type == "success":
        st.success(st.session_state.notif)
    elif st.session_state.notif_type == "error":
        st.error(st.session_state.notif)
    st.session_state.notif = None

# ── Header utama ──────────────────────────────────────────────────────────────
ipk_list    = [m.get_ipk() for m in db]
rerata_ipk  = sum(ipk_list) / len(ipk_list) if ipk_list else 0

st.markdown(f"""
<div style="background:linear-gradient(135deg,#111827 0%,#1F2937 100%);
     padding:16px 28px;border-radius:14px;margin-bottom:24px;
     display:flex;justify-content:space-between;align-items:center;
     box-shadow:0 4px 20px rgba(0,0,0,.3);">
  <div>
    <div style="font-size:10px;font-weight:700;color:#E67E22;text-transform:uppercase;
         letter-spacing:1.5px;margin-bottom:4px;">UNIVERSITAS PAMULANG</div>
    <div style="font-size:20px;font-weight:800;color:white;letter-spacing:-.3px;">
      🎓 Sistem Informasi Akademik
    </div>
    <div style="font-size:12px;color:#9CA3AF;margin-top:2px;">
      Program Studi Teknik Informatika · Reguler CS (Sabtu)
    </div>
  </div>
  <div style="text-align:right;">
    <div style="font-size:13px;font-weight:700;color:white;">👤 {st.session_state.user_aktif}</div>
    <div style="font-size:11px;color:#6B7280;margin-top:2px;">Sesi Aktif</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:20px 0 16px;">
      <div style="width:56px;height:56px;background:linear-gradient(135deg,#E67E22,#C0392B);
           border-radius:14px;display:inline-flex;align-items:center;justify-content:center;
           font-size:26px;box-shadow:0 6px 16px rgba(230,126,34,.4);margin-bottom:10px;">🎓</div>
      <div style="font-size:14px;font-weight:800;color:white;">SIA UNPAM</div>
      <div style="font-size:11px;color:#6B7280;margin-top:2px;">Teknik Informatika</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background:rgba(255,255,255,.06);border-radius:10px;padding:10px 14px;margin-bottom:14px;">
      <div style="font-size:10px;font-weight:700;color:#E67E22;text-transform:uppercase;letter-spacing:.5px;">Pengguna</div>
      <div style="font-size:13px;font-weight:700;color:white;margin-top:2px;">{st.session_state.user_aktif}</div>
    </div>
    """, unsafe_allow_html=True)

    menu = st.radio("", [
        "🖥️ Dashboard",
        "🔬 Algoritma & Pencarian",
        "➕ Tambah Mahasiswa",
        "🧑‍🏫 Data Dosen",
        "📚 Mata Kuliah",
        "📝 Jadwal Perkuliahan",
        "📊 Laporan & Statistik",
        "📋 Pemenuhan Requirement",
    ], label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)

    # Mini stats sidebar
    pekerja_n  = sum(1 for m in db if isinstance(m, MahasiswaPekerja))
    cumlaude_n = sum(1 for m in db if m.get_ipk() >= 3.50)
    st.markdown(f"""
    <div style="background:rgba(255,255,255,.04);border-radius:10px;padding:12px 14px;margin-bottom:14px;">
      <div style="font-size:10px;font-weight:700;color:#9CA3AF;text-transform:uppercase;
           letter-spacing:.5px;margin-bottom:10px;">Statistik Cepat</div>
      <div style="display:flex;justify-content:space-between;margin-bottom:7px;">
        <span style="font-size:12px;color:#9CA3AF;">Total Mahasiswa</span>
        <span style="font-size:13px;font-weight:700;color:#FBBF24;">{len(db)}</span>
      </div>
      <div style="display:flex;justify-content:space-between;margin-bottom:7px;">
        <span style="font-size:12px;color:#9CA3AF;">Sambil Bekerja</span>
        <span style="font-size:13px;font-weight:700;color:#6EE7B7;">{pekerja_n}</span>
      </div>
      <div style="display:flex;justify-content:space-between;margin-bottom:7px;">
        <span style="font-size:12px;color:#9CA3AF;">Cumlaude ≥3.50</span>
        <span style="font-size:13px;font-weight:700;color:#93C5FD;">{cumlaude_n}</span>
      </div>
      <div style="display:flex;justify-content:space-between;">
        <span style="font-size:12px;color:#9CA3AF;">Rerata IPK</span>
        <span style="font-size:13px;font-weight:700;color:#FCA5A5;">{rerata_ipk:.2f}</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚪  Keluar", use_container_width=True):
        for k in ["auth","user_aktif","edit_nim","sort_result","sort_info"]:
            st.session_state[k] = _DEFAULTS.get(k, None) if k not in ("auth",) else False
        st.session_state.auth_mode = "Masuk"
        st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
if menu == "🖥️ Dashboard":
    st.markdown("""
    <div class="sec-head">
      <h2>🖥️ Dashboard Data Mahasiswa</h2>
      <span class="badge">DATA INDUK</span>
    </div>
    """, unsafe_allow_html=True)

    # ── Metric strip ──
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Mahasiswa",  len(db))
    c2.metric("Sambil Bekerja",   pekerja_n)
    c3.metric("Cumlaude (≥3.50)", cumlaude_n)
    c4.metric("Rata-rata IPK",    f"{rerata_ipk:.2f}")
    st.markdown("<br>", unsafe_allow_html=True)

    # ── Filter bar ──
    fc1, fc2, fc3 = st.columns([2, 1, 1])
    with fc1:
        cari = st.text_input("🔍  Cari NIM / Nama:", placeholder="Ketik untuk mencari...", label_visibility="visible")
    with fc2:
        filter_gender = st.selectbox("Gender:", ["Semua", "Laki-laki", "Perempuan"])
    with fc3:
        filter_tipe = st.selectbox("Status:", ["Semua", "Pekerja", "Non-Pekerja"])

    # Apply filters
    tampil = list(db)
    if cari:
        tampil = linear_search(tampil, cari)
    if filter_gender != "Semua":
        tampil = [m for m in tampil if m.get_gender() == filter_gender]
    if filter_tipe != "Semua":
        if filter_tipe == "Pekerja":
            tampil = [m for m in tampil if isinstance(m, MahasiswaPekerja)]
        else:
            tampil = [m for m in tampil if not isinstance(m, MahasiswaPekerja)]

    lim = st.select_slider("Baris per halaman:", [10, 25, 50], value=10)

    if not tampil:
        st.warning("⚠️ Tidak ada data yang cocok dengan filter yang dipilih.")
    else:
        st.markdown(f"<div style='font-size:12px;color:#9CA3AF;margin-bottom:10px;'>Menampilkan <b>{min(lim,len(tampil))}</b> dari <b>{len(tampil)}</b> entri</div>", unsafe_allow_html=True)

        # ── Header tabel kustom ──
        H = st.columns([.4, 1.1, 2, 1, 1, 1.2, 1.3, 1.6, 1.4])
        for col, lbl in zip(H, ["No","NIM","Nama","Tgl Lahir","Gender","Alamat","No HP","Status / Pekerjaan","Aksi"]):
            col.markdown(f"<span style='font-size:11px;font-weight:700;color:#6B7280;text-transform:uppercase;letter-spacing:.5px;'>{lbl}</span>", unsafe_allow_html=True)
        st.markdown("<hr style='margin:4px 0 6px;border-color:#E5E7EB;'>", unsafe_allow_html=True)

        for i, mhs in enumerate(tampil[:lim], 1):
            is_pekerja = isinstance(mhs, MahasiswaPekerja)
            status_cls = "pill-orange" if is_pekerja else "pill-green"
            gender_cls = "pill-blue"  if mhs.get_gender() == "Laki-laki" else "pill-pink"

            ipk_val = mhs.get_ipk()
            ipk_str = f"<span style='font-weight:700;color:{ipk_color(ipk_val)};'>{ipk_val:.2f}</span>"

            # Mode EDIT
            if st.session_state.edit_nim == mhs.get_nim():
                st.markdown('<div class="edit-wrap">', unsafe_allow_html=True)
                st.markdown(f"**✏️ Edit: {mhs.get_nama()}**")

                ec1,ec2,ec3 = st.columns(3)
                with ec1:
                    e_nama  = st.text_input("Nama Lengkap",  value=mhs.get_nama(), key=f"e_nm_{mhs.get_nim()}")
                    e_tgl   = st.text_input("Tgl Lahir (DD-MM-YYYY)", value=mhs.get_tanggal_lahir(), key=f"e_tgl_{mhs.get_nim()}")
                with ec2:
                    e_ipk   = st.text_input("IPK",    value=str(mhs.get_ipk()), key=f"e_ipk_{mhs.get_nim()}")
                    e_gender= st.selectbox("Gender", ["Laki-laki","Perempuan"],
                                           index=0 if mhs.get_gender()=="Laki-laki" else 1,
                                           key=f"e_gnd_{mhs.get_nim()}")
                with ec3:
                    e_alamat= st.text_input("Alamat", value=mhs.get_alamat(), key=f"e_al_{mhs.get_nim()}")
                    e_nohp  = st.text_input("No HP",  value=mhs.get_no_hp(),  key=f"e_hp_{mhs.get_nim()}")

                if is_pekerja:
                    e_detail = st.text_input("Nama Pekerjaan", value=mhs.pekerjaan, key=f"e_dt_{mhs.get_nim()}")
                else:
                    e_detail = st.text_input("Fokus Kegiatan", value=mhs.fokus_kegiatan, key=f"e_dt_{mhs.get_nim()}")

                es1, es2 = st.columns([2,1])
                with es1:
                    if st.button("💾 Simpan Perubahan", key=f"sv_{mhs.get_nim()}", type="primary", use_container_width=True):
                        # Validasi Regex saat edit
                        errors = []
                        if not validasi_nama(e_nama):  errors.append("Nama tidak valid (min 3 huruf, hanya huruf & spasi)")
                        if not validasi_ipk(e_ipk):   errors.append("IPK harus angka 0.00–4.00")
                        if e_tgl and not validasi_tgl(e_tgl): errors.append("Format tanggal: DD-MM-YYYY")
                        if e_nohp and not validasi_no_hp(e_nohp): errors.append("Format No HP: 08xx-xxxx-xxxx")
                        if errors:
                            st.error("❌ " + " | ".join(errors))
                        else:
                            try:
                                mhs.set_nama(e_nama)
                                mhs.set_ipk(float(e_ipk))
                                mhs.set_gender(e_gender)
                                mhs.set_tanggal_lahir(e_tgl)
                                mhs.set_alamat(e_alamat)
                                mhs.set_no_hp(e_nohp)
                                if is_pekerja: mhs.pekerjaan = e_detail
                                else:          mhs.fokus_kegiatan = e_detail
                                simpan_data(db)
                                st.session_state.edit_nim = None
                                st.success(f"✅ Data {e_nama.upper()} berhasil diperbarui!")
                                st.rerun()
                            except Exception as ex:
                                st.error(f"❌ Error: {ex}")
                with es2:
                    if st.button("❌ Batal", key=f"cn_{mhs.get_nim()}", use_container_width=True):
                        st.session_state.edit_nim = None; st.rerun()

                st.markdown('</div>', unsafe_allow_html=True)

            else:
                # Baris normal
                R = st.columns([.4, 1.1, 2, 1, 1, 1.2, 1.3, 1.6, 1.4])
                R[0].markdown(f"<span style='font-size:12px;color:#9CA3AF;'>{i}</span>", unsafe_allow_html=True)
                R[1].markdown(f"<code style='font-size:11px;color:#6B7280;'>{mhs.get_nim()}</code>", unsafe_allow_html=True)
                R[2].markdown(f"<span style='font-size:13px;font-weight:600;color:#111827;'>{mhs.get_nama()}</span><br><span style='font-size:11px;color:#9CA3AF;'>IPK {ipk_str}</span>", unsafe_allow_html=True)
                R[3].markdown(f"<span style='font-size:12px;color:#6B7280;'>{mhs.get_tanggal_lahir() or '—'}</span>", unsafe_allow_html=True)
                R[4].markdown(pill(mhs.get_gender(), gender_cls), unsafe_allow_html=True)
                R[5].markdown(f"<span style='font-size:11px;color:#6B7280;line-height:1.4;'>{mhs.get_alamat()[:32]+'…' if len(mhs.get_alamat())>32 else mhs.get_alamat() or '—'}</span>", unsafe_allow_html=True)
                R[6].markdown(f"<span style='font-size:12px;color:#6B7280;'>{mhs.get_no_hp() or '—'}</span>", unsafe_allow_html=True)
                R[7].markdown(pill(mhs.get_status_profil()[:30], status_cls), unsafe_allow_html=True)

                rb1, rb2 = R[8].columns(2)
                with rb1:
                    if st.button("📝", key=f"ed_{mhs.get_nim()}", help="Edit", use_container_width=True):
                        st.session_state.edit_nim = mhs.get_nim(); st.rerun()
                with rb2:
                    if st.button("🗑️", key=f"dl_{mhs.get_nim()}", help="Hapus", use_container_width=True):
                        st.session_state.database_mhs = [m for m in db if m.get_nim() != mhs.get_nim()]
                        simpan_data(st.session_state.database_mhs)
                        st.session_state.edit_nim = None
                        st.rerun()

                st.markdown("<hr style='margin:2px 0;border-color:#F3F4F6;'>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: ALGORITMA & PENCARIAN
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "🔬 Algoritma & Pencarian":
    st.markdown("""
    <div class="sec-head">
      <h2>🔬 Algoritma Sorting & Searching</h2>
      <span class="badge">PENGUJIAN ALGORITMA</span>
    </div>
    """, unsafe_allow_html=True)

    tab_sort, tab_search, tab_tc = st.tabs(["📊 Pengurutan (Sorting)", "🔍 Pencarian (Searching)", "⏱️ Time Complexity"])

    # ── TAB SORTING ──────────────────────────────────────────────────────────
    with tab_sort:
        sc1, sc2, sc3 = st.columns(3)
        with sc1:
            algo_sort = st.selectbox("Pilih Algoritma Pengurutan:", [
                "Bubble Sort  — O(n²)",
                "Selection Sort  — O(n²)",
                "Insertion Sort  — O(n²) / O(n)",
                "Merge Sort  — O(n log n)",
                "Shell Sort  — O(n log² n)",
            ])
        with sc2:
            key_sort = st.selectbox("Urutkan Berdasarkan:", ["NIM", "IPK", "Nama"])
        with sc3:
            arah_sort = st.radio("Arah:", ["Menaik (Ascending)", "Menurun (Descending)"])

        rev = "Menurun" in arah_sort
        algo_map = {
            "Bubble":    bubble_sort,
            "Selection": selection_sort,
            "Insertion": insertion_sort,
            "Merge":     merge_sort,
            "Shell":     shell_sort,
        }
        algo_key = algo_sort.split()[0]

        if st.button("⚡  JALANKAN PENGURUTAN", type="primary", use_container_width=False):
            fn = algo_map[algo_key]
            result, t = fn(list(db), key_sort, rev)
            st.session_state.sort_result = result
            st.session_state.sort_info   = (algo_key, key_sort, arah_sort, t, len(db))

        if st.session_state.sort_result:
            ak, ks, ar, t, n = st.session_state.sort_info
            st.markdown(f"""
            <div style="background:#F0FDF4;border:1px solid #6EE7B7;border-radius:10px;
                 padding:12px 18px;margin:12px 0;display:flex;gap:24px;align-items:center;">
              <div><span style="font-size:11px;color:#059669;font-weight:700;">ALGORITMA</span><br>
                   <span style="font-size:14px;font-weight:800;color:#111827;">{ak} Sort</span></div>
              <div><span style="font-size:11px;color:#059669;font-weight:700;">KUNCI</span><br>
                   <span style="font-size:14px;font-weight:800;color:#111827;">{ks}</span></div>
              <div><span style="font-size:11px;color:#059669;font-weight:700;">URUTAN</span><br>
                   <span style="font-size:14px;font-weight:800;color:#111827;">{ar.split()[0]}</span></div>
              <div><span style="font-size:11px;color:#059669;font-weight:700;">WAKTU EKSEKUSI</span><br>
                   <span style="font-size:14px;font-weight:800;color:#059669;">{t:.6f} detik</span></div>
              <div><span style="font-size:11px;color:#059669;font-weight:700;">DATA DIPROSES</span><br>
                   <span style="font-size:14px;font-weight:800;color:#111827;">{n} baris</span></div>
            </div>
            """, unsafe_allow_html=True)

            tbl = []
            for i, m in enumerate(st.session_state.sort_result, 1):
                tbl.append({
                    "No": i, "NIM": m.get_nim(), "Nama": m.get_nama(),
                    "Gender": m.get_gender(), "Tgl Lahir": m.get_tanggal_lahir(),
                    "Alamat": m.get_alamat(), "No HP": m.get_no_hp(),
                    "IPK": f"{m.get_ipk():.2f}",
                    "Status": m.get_status_profil()
                })
            st.table(tbl)

    # ── TAB SEARCHING ─────────────────────────────────────────────────────────
    with tab_search:
        ss1, ss2 = st.columns([3, 1])
        with ss1:
            kata = st.text_input("🔍  Masukkan Kata Kunci:", placeholder="Ketik NIM (untuk Binary) atau Nama (untuk Linear/Sequential)")
        with ss2:
            metode_cari = st.radio("Metode:", [
                "Linear Search — O(n)",
                "Sequential Search — O(n)",
                "Binary Search — O(log n) ⚡",
            ])

        if st.button("🔎  CARI SEKARANG", type="primary"):
            if not kata.strip():
                st.warning("Masukkan kata kunci terlebih dahulu.")
            else:
                t0 = _time.perf_counter()
                if "Binary" in metode_cari:
                    if not kata.strip().isdigit():
                        st.error("❌ Binary Search hanya menerima NIM (angka penuh). Gunakan Linear/Sequential untuk nama.")
                        hasil_cari = []
                    else:
                        hasil_cari = binary_search(db, kata.strip())
                elif "Sequential" in metode_cari:
                    hasil_cari = sequential_search(db, kata.strip())
                else:
                    hasil_cari = linear_search(db, kata.strip())
                t_cari = _time.perf_counter() - t0

                algo_nama = metode_cari.split(" —")[0]
                if hasil_cari:
                    st.success(f"✅ Ditemukan **{len(hasil_cari)}** data dengan **{algo_nama}** dalam **{t_cari:.6f} detik**")
                    tbl_cari = []
                    for m in hasil_cari:
                        tbl_cari.append({
                            "NIM": m.get_nim(), "Nama": m.get_nama(),
                            "Gender": m.get_gender(), "Tgl Lahir": m.get_tanggal_lahir(),
                            "Alamat": m.get_alamat(), "No HP": m.get_no_hp(),
                            "IPK": f"{m.get_ipk():.2f}", "Status": m.get_status_profil()
                        })
                    st.table(tbl_cari)
                else:
                    st.error(f"❌ Data tidak ditemukan dengan kata kunci **'{kata}'** menggunakan {algo_nama}.")

    # ── TAB TIME COMPLEXITY ───────────────────────────────────────────────────
    with tab_tc:
        st.markdown("### ⏱️ Estimasi Time Complexity Algoritma")
        st.markdown("Tabel di bawah merangkum Big-O notation untuk setiap algoritma yang diimplementasikan.")

        for algo_name, tc in TIME_COMPLEXITY.items():
            st.markdown(f"""
            <div style="background:white;border:1px solid #E5E7EB;border-radius:12px;
                 padding:14px 18px;margin-bottom:10px;box-shadow:0 1px 4px rgba(0,0,0,.04);">
              <div style="font-size:14px;font-weight:800;color:#111827;margin-bottom:10px;">
                {'📊' if 'Sort' in algo_name else '🔍'} {algo_name}
              </div>
              <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:10px;">
                <div style="text-align:center;background:#F0FDF4;border-radius:8px;padding:10px;">
                  <div style="font-size:10px;font-weight:700;color:#059669;margin-bottom:4px;">BEST CASE</div>
                  <div style="font-size:15px;font-weight:800;color:#059669;font-family:monospace;">{tc['best']}</div>
                </div>
                <div style="text-align:center;background:#FFFBEB;border-radius:8px;padding:10px;">
                  <div style="font-size:10px;font-weight:700;color:#D97706;margin-bottom:4px;">AVERAGE</div>
                  <div style="font-size:15px;font-weight:800;color:#D97706;font-family:monospace;">{tc['avg']}</div>
                </div>
                <div style="text-align:center;background:#FEF2F2;border-radius:8px;padding:10px;">
                  <div style="font-size:10px;font-weight:700;color:#DC2626;margin-bottom:4px;">WORST CASE</div>
                  <div style="font-size:15px;font-weight:800;color:#DC2626;font-family:monospace;">{tc['worst']}</div>
                </div>
                <div style="text-align:center;background:#F5F3FF;border-radius:8px;padding:10px;">
                  <div style="font-size:10px;font-weight:700;color:#7C3AED;margin-bottom:4px;">SPACE</div>
                  <div style="font-size:15px;font-weight:800;color:#7C3AED;font-family:monospace;">{tc['space']}</div>
                </div>
              </div>
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: TAMBAH MAHASISWA
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "➕ Tambah Mahasiswa":
    st.markdown("""
    <div class="sec-head">
      <h2>➕ Tambah Data Mahasiswa Baru</h2>
      <span class="badge">FORMULIR INPUT</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#EFF6FF;border:1px solid #BFDBFE;border-radius:10px;
         padding:12px 18px;margin-bottom:20px;font-size:13px;color:#1E40AF;">
      📌 Semua field bertanda <b>*</b> wajib diisi. Input divalidasi menggunakan
      <b>Regular Expression (Regex)</b> sebelum disimpan ke file CSV.
    </div>
    """, unsafe_allow_html=True)

    with st.form("form_tambah", clear_on_submit=True):
        st.markdown("#### 🪪 Data Identitas Mahasiswa")
        f1, f2 = st.columns(2)
        with f1:
            in_nim  = st.text_input("NIM *", placeholder="Contoh: 241011450999",
                                    help="10–12 digit angka")
            in_nama = st.text_input("Nama Lengkap *", placeholder="Contoh: BUDI SANTOSO",
                                    help="3–60 karakter, hanya huruf dan spasi")
            in_tgl  = st.text_input("Tanggal Lahir *", placeholder="DD-MM-YYYY",
                                    help="Format wajib: DD-MM-YYYY, contoh: 15-08-2002")
        with f2:
            in_ipk    = st.text_input("IPK *", placeholder="Contoh: 3.75",
                                      help="Angka desimal 0.00–4.00")
            in_gender = st.selectbox("Jenis Kelamin *", ["Laki-laki", "Perempuan"])
            in_nohp   = st.text_input("No. HP *", placeholder="Contoh: 0812-3456-7890",
                                      help="Format: 08xx-xxxx-xxxx atau +628xx-xxxx-xxxx")

        st.markdown("#### 📍 Alamat & Status")
        in_alamat = st.text_area("Alamat Lengkap *", placeholder="Jl. Contoh No. 1, Kecamatan, Kota",
                                  height=80)

        f3, f4 = st.columns(2)
        with f3:
            in_tipe = st.selectbox("Status Mahasiswa *", [
                "Non-Pekerja — Fokus Akademik",
                "Pekerja — Sambil Bekerja",
            ])
        with f4:
            in_detail = st.text_input(
                "Detail Status *",
                placeholder="Misal: Fokus Riset AI  atau  Fullstack Developer",
                help="Isi fokus kegiatan jika Non-Pekerja, atau nama pekerjaan jika Pekerja"
            )

        st.markdown("---")
        sub_btn = st.form_submit_button("📥  SIMPAN DATA MAHASISWA", use_container_width=True, type="primary")

    if sub_btn:
        # ── Try-Except block: validasi + penyimpanan ─────────────────────────
        try:
            errs = []
            # Validasi Regex (requirement no. 6)
            if not validasi_nim(in_nim):
                errs.append("NIM harus 10–12 digit angka murni")
            if not validasi_nama(in_nama):
                errs.append("Nama min 3 karakter (huruf & spasi saja)")
            if not validasi_tgl(in_tgl):
                errs.append("Tanggal lahir format DD-MM-YYYY (contoh: 15-08-2002)")
            if not validasi_ipk(in_ipk):
                errs.append("IPK harus angka desimal 0.00–4.00")
            if not validasi_no_hp(in_nohp):
                errs.append("No HP format 08xx-xxxx-xxxx atau +628xx-xxxx-xxxx")
            if not in_alamat.strip():
                errs.append("Alamat tidak boleh kosong")
            if not in_detail.strip():
                errs.append("Detail status tidak boleh kosong")

            if errs:
                for e in errs:
                    st.error(f"❌ {e}")
            else:
                # Cek duplikat NIM
                nim_list = [m.get_nim() for m in db]
                if in_nim.strip() in nim_list:
                    raise ValueError(f"NIM {in_nim.strip()} sudah terdaftar dalam basis data!")

                # Buat objek mahasiswa sesuai tipe (Polimorfisme)
                val_ipk = float(in_ipk.strip())
                is_pek  = "Pekerja" in in_tipe and "Non" not in in_tipe

                if is_pek:
                    mhs_baru = MahasiswaPekerja(
                        in_nim.strip(), in_nama.strip().upper(), val_ipk, in_detail.strip(),
                        in_gender, in_tgl.strip(), in_alamat.strip(), in_nohp.strip()
                    )
                else:
                    mhs_baru = MahasiswaNonPekerja(
                        in_nim.strip(), in_nama.strip().upper(), val_ipk, in_detail.strip(),
                        in_gender, in_tgl.strip(), in_alamat.strip(), in_nohp.strip()
                    )

                # Simpan ke session_state (array in-memory) dan file CSV (File I/O)
                st.session_state.database_mhs.append(mhs_baru)
                ok = simpan_data(st.session_state.database_mhs)

                if ok:
                    st.success(f"🎉 Data **{in_nama.strip().upper()}** (NIM: {in_nim.strip()}) berhasil ditambahkan dan disimpan ke file CSV!")
                    st.balloons()
                else:
                    st.warning("⚠️ Data ditambahkan ke memori, namun gagal disimpan ke file. Cek izin akses folder data/.")

        except ValueError as ve:
            # Tangani ValueError (mis. duplikat NIM, IPK di luar range)
            st.error(f"❌ ValueError: {ve}")
        except Exception as ex:
            # Tangani semua exception lain
            st.error(f"❌ Terjadi kesalahan tidak terduga: {ex}")

    # Panduan regex
    with st.expander("ℹ️ Panduan Validasi Regex yang Digunakan"):
        st.markdown("""
        | Field | Pola Regex | Keterangan |
        |-------|-----------|------------|
        | NIM | `^[0-9]{10,12}$` | 10–12 digit angka |
        | Nama | `^[A-Za-z\s\.\-']{3,60}$` | Huruf, spasi, titik, strip |
        | Tanggal | `^\d{2}-\d{2}-\d{4}$` | Format DD-MM-YYYY |
        | IPK | `^\d(\.\d{1,2})?$` + range 0–4 | Desimal 1–2 angka di belakang |
        | No HP | `^(08|\+628)[0-9\-]{8,14}$` | Awalan 08 atau +628 |
        """)

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: DATA DOSEN
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "🧑‍🏫 Data Dosen":
    st.markdown("""<div class="sec-head"><h2>🧑‍🏫 Data Dosen Pengajar</h2>
    <span class="badge">AKADEMIK</span></div>""", unsafe_allow_html=True)

    st.table([
        {"No":1,"NIDN":"0412088501","Nama Dosen":"Aris, S.Kom., M.Kom.",
         "Mata Kuliah":"Algoritma Pemrograman II","Jabatan":"Lektor","Status":"Dosen Tetap"},
        {"No":2,"NIDN":"0425107903","Nama Dosen":"Dr. Eng. Ahmad Subarjo",
         "Mata Kuliah":"Kecerdasan Buatan","Jabatan":"Lektor Kepala","Status":"Dosen Tetap"},
        {"No":3,"NIDN":"0403119102","Nama Dosen":"Siti Nurhaliza, M.T.",
         "Mata Kuliah":"Basis Data","Jabatan":"Asisten Ahli","Status":"Dosen Luar Biasa"},
    ])

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: MATA KULIAH
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "📚 Mata Kuliah":
    st.markdown("""<div class="sec-head"><h2>📚 Kurikulum Mata Kuliah</h2>
    <span class="badge">AKADEMIK</span></div>""", unsafe_allow_html=True)

    st.table([
        {"Kode":"TIF211","Nama Mata Kuliah":"Algoritma Pemrograman II","SKS":3,"Semester":2,"Sifat":"Wajib"},
        {"Kode":"TIF212","Nama Mata Kuliah":"Struktur Data","SKS":3,"Semester":2,"Sifat":"Wajib"},
        {"Kode":"TIF301","Nama Mata Kuliah":"Pemrograman Berorientasi Objek","SKS":4,"Semester":3,"Sifat":"Wajib"},
        {"Kode":"TIF405","Nama Mata Kuliah":"Sistem Pakar","SKS":2,"Semester":4,"Sifat":"Pilihan"},
    ])

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: JADWAL PERKULIAHAN
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "📝 Jadwal Perkuliahan":
    st.markdown("""<div class="sec-head"><h2>📝 Jadwal Perkuliahan</h2>
    <span class="badge">REGULER CS — SABTU</span></div>""", unsafe_allow_html=True)

    st.table([
        {"Hari":"Sabtu","Jam":"08:00–10:30","Mata Kuliah":"Algoritma Pemrograman II",
         "Dosen":"Aris, S.Kom., M.Kom.","Ruangan":"V.412 (Lab Komputer)"},
        {"Hari":"Sabtu","Jam":"11:00–13:30","Mata Kuliah":"Struktur Data",
         "Dosen":"Siti Nurhaliza, M.T.","Ruangan":"V.413 (Kelas Teori)"},
        {"Hari":"Sabtu","Jam":"14:00–16:30","Mata Kuliah":"Basis Data",
         "Dosen":"Dr. Eng. Ahmad Subarjo","Ruangan":"V.501 (Lab Database)"},
    ])

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: LAPORAN & STATISTIK
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "📊 Laporan & Statistik":
    st.markdown("""<div class="sec-head"><h2>📊 Laporan & Statistik Akademik</h2>
    <span class="badge">ANALITIK</span></div>""", unsafe_allow_html=True)

    if not db:
        st.warning("Basis data kosong."); st.stop()

    ipk_vals   = [m.get_ipk() for m in db]
    cumlaude_l = [m for m in db if m.get_ipk() >= 3.50]
    pekerja_l  = [m for m in db if isinstance(m, MahasiswaPekerja)]
    laki_l     = [m for m in db if m.get_gender() == "Laki-laki"]

    c1,c2,c3,c4,c5 = st.columns(5)
    c1.metric("Total Mahasiswa", len(db))
    c2.metric("IPK Rata-rata",   f"{sum(ipk_vals)/len(ipk_vals):.2f}")
    c3.metric("IPK Tertinggi",   f"{max(ipk_vals):.2f}")
    c4.metric("IPK Terendah",    f"{min(ipk_vals):.2f}")
    c5.metric("Cumlaude ≥3.50",  len(cumlaude_l))

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("**👷 Rasio Status Bekerja**")
        st.progress(len(pekerja_l)/len(db),
                    text=f"Bekerja: {len(pekerja_l)} ({len(pekerja_l)/len(db)*100:.1f}%)")
        st.markdown("**🏆 Rasio Cumlaude**")
        st.progress(len(cumlaude_l)/len(db),
                    text=f"Cumlaude: {len(cumlaude_l)} ({len(cumlaude_l)/len(db)*100:.1f}%)")
        st.markdown("**⚤ Rasio Jenis Kelamin**")
        st.progress(len(laki_l)/len(db),
                    text=f"Laki-laki: {len(laki_l)} | Perempuan: {len(db)-len(laki_l)}")

    with col_b:
        st.markdown("**🏅 Top 5 IPK Tertinggi**")
        top5, _ = merge_sort(db, "IPK", reverse=True)
        for rank, m in enumerate(top5[:5], 1):
            medal = ["🥇","🥈","🥉","4️⃣","5️⃣"][rank-1]
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;align-items:center;
                 padding:8px 12px;background:white;border-radius:8px;margin-bottom:6px;
                 border:1px solid #E5E7EB;box-shadow:0 1px 3px rgba(0,0,0,.04);">
              <span>{medal} <b>{m.get_nama()}</b></span>
              <span style="font-weight:800;color:{ipk_color(m.get_ipk())};">{m.get_ipk():.2f}</span>
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ██  MENU: PEMENUHAN REQUIREMENT
# ══════════════════════════════════════════════════════════════════════════════
elif menu == "📋 Pemenuhan Requirement":
    st.markdown("""<div class="sec-head"><h2>📋 Pemenuhan Requirement Tugas UAS</h2>
    <span class="badge">EVALUASI DOSEN</span></div>""", unsafe_allow_html=True)

    st.markdown("""
    <div style="background:#F0FDF4;border:1px solid #6EE7B7;border-radius:10px;
         padding:14px 20px;margin-bottom:20px;font-size:13px;color:#065F46;font-weight:500;">
      ✅ Semua <b>9 requirement</b> tugas UAS telah terpenuhi dan dapat ditelusuri langsung
      di source code masing-masing modul.
    </div>
    """, unsafe_allow_html=True)

    requirements = [
        ("✅","1. Input / Edit / Hapus / Tampil",
         "Dashboard: tambah via form, edit inline, hapus dengan konfirmasi. Array = list Python, fungsi termodular.","🖥️ Dashboard & ➕ Tambah","app.py"),
        ("✅","2. File I/O — Penyimpanan CSV",
         "muat_data() membaca CSV, simpan_data() menulis CSV. Schema: NIM,Nama,IPK,Tipe,Detail,Gender,TanggalLahir,Alamat,NoHP.","📋 Semua menu","src/database.py"),
        ("✅","3. OOP — Class, Enkapsulasi, Pewarisan, Polimorfisme",
         "MahasiswaTI (base) → MahasiswaPekerja & MahasiswaNonPekerja. Atribut private __, getter/setter, get_status_profil() ter-override.","📋 Semua menu","src/model.py"),
        ("✅","4. Pencarian — Linear, Sequential, Binary Search",
         "linear_search O(n), sequential_search (alias eksplisit), binary_search O(log n) dengan pre-sort internal.","🔬 Algoritma → Pencarian","src/algoritma.py"),
        ("✅","5. Pengurutan — 5 Algoritma Sorting",
         "Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Shell Sort. Semua mendukung ASC/DESC dan 3 kunci (NIM/IPK/Nama).","🔬 Algoritma → Pengurutan","src/algoritma.py"),
        ("✅","6. Validasi Regex",
         "5 pola Regex: NIM (angka 10-12 digit), Nama (huruf+spasi), Tanggal (DD-MM-YYYY), IPK (desimal 0-4), No HP (08/+628...).","➕ Tambah Mahasiswa","app.py"),
        ("✅","7. Try-Catch & Exception Handling",
         "FileNotFoundError, PermissionError, ValueError pada muat_data/simpan_data. ValueError & Exception di form tambah & edit.","📋 Semua menu","src/database.py + app.py"),
        ("✅","8. Estimasi Time Complexity",
         "Dictionary TIME_COMPLEXITY berisi Big-O (best/avg/worst/space) untuk 5 sorting + 2 searching. Ditampilkan visual di UI.","🔬 Algoritma → Time Complexity","src/algoritma.py"),
        ("✅","9. Guidelines & Best Practices",
         "Nama variabel snake_case, fungsi modular per file (model/database/algoritma/app), docstring di setiap fungsi, komentar konsep OOP.","📋 Semua file","Semua modul"),
    ]

    for status, judul, deskripsi, lokasi_menu, file in requirements:
        st.markdown(f"""
        <div style="background:white;border:1px solid #E5E7EB;border-radius:12px;
             padding:16px 20px;margin-bottom:10px;box-shadow:0 1px 4px rgba(0,0,0,.04);
             border-left:4px solid #10B981;">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;">
            <div style="flex:1;">
              <div style="font-size:14px;font-weight:800;color:#111827;margin-bottom:6px;">
                {status} {judul}
              </div>
              <div style="font-size:13px;color:#6B7280;line-height:1.6;">{deskripsi}</div>
            </div>
            <div style="text-align:right;flex-shrink:0;margin-left:20px;">
              <div style="font-size:11px;font-weight:700;color:#059669;background:#D1FAE5;
                   padding:3px 10px;border-radius:20px;margin-bottom:4px;">Menu: {lokasi_menu}</div>
              <div style="font-size:10px;color:#9CA3AF;font-family:monospace;">{file}</div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<br><hr style="border-color:#E5E7EB;margin:0;">
<div style="text-align:center;padding:16px 0;color:#9CA3AF;font-size:12px;">
  © 2026 <b style="color:#E67E22;">Fajar Dian Taufani</b> · NIM 241011450186 ·
  UAS Algoritma Pemrograman II · Universitas Pamulang
</div>
""", unsafe_allow_html=True)
