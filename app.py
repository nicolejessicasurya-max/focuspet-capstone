import streamlit as st
import time
from logic import get_initial_tasks, add_task, update_task, delete_task, filter_tasks, buy_accessory, get_summary_stats, export_tasks_to_json
from pets import draw_cozy_pet

st.set_page_config(page_title="FocusPet Cozy - Capstone", page_icon="🧸", layout="centered")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); color: #f8fafc; }
[data-testid="stSidebar"] { background: #111827; border-right: 1px solid #334155; }
[data-testid="stMetricValue"] { color: #fbbf24 !important; font-weight: 800; }
@keyframes breathe { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-5px); } }
.pet-wrap { animation: breathe 3.5s ease-in-out infinite; display: inline-block; }
.cozy-card { background: rgba(30, 41, 59, 0.75); border: 1px solid #475569; border-radius: 22px; padding: 18px; }
.timer-box { background: #1e293b; border: 2px solid #94a3b8; border-radius: 22px; padding: 26px; text-align: center; margin: 16px 0; }
</style>
""", unsafe_allow_html=True)

for k, v in [("tasks", get_initial_tasks()), ("xp", 0), ("total_xp", 0), ("owned", []), ("equipped", []), ("running", False)]:
    if k not in st.session_state:
        st.session_state[k] = v

BUDDIES = {
    "🐻 Beruang Cokelat (Koko)": "Halo! Koko siap nemenin kamu belajar pelan-pelan sampai selesai.",
    "🐱 Kucing Oyen (Mochi)": "Meow~ Mochi duduk manis di sini nemenin kamu fokus ya!",
    "🐶 Anjing Bernese (Bruno)": "Guk! Bruno senang banget kalau diajak belajar bareng kamu!",
}
SHOP = {
    "👓 Kacamata Baca Tipis": 150,
    "🕶️ Kacamata Hitam Keren": 250,
    "🎀 Pita Leher Hitam": 350,
    "🧣 Syal Rajut Merah": 500,
    "🎧 Headphone Beige": 750,
    "🧢 Topi Baret Cokelat": 1000
}
DURATIONS = {"⚡ Mode Uji Demo (5 Detik)": (5, 50), "🟢 Sesi Singkat (10 Menit)": (600, 40), "🟡 Pomodoro (25 Menit)": (1500, 100), "🔴 Maraton (45 Menit)": (2700, 200)}

with st.sidebar:
    st.markdown("## 🧸 Toko & Lemari Cozy")
    c1, c2 = st.columns(2)
    c1.metric("✨ Saldo XP", st.session_state.xp)
    c2.metric("🌱 Level", f"Lv. {(st.session_state.total_xp // 100) + 1}")
    st.divider()
    item = st.selectbox("Pilih Aksesoris:", list(SHOP.keys()))
    cost = SHOP[item]
    st.progress(min(st.session_state.xp / cost, 1.0), text=f"Harga: {cost} XP")
    if st.button("🛍️ Beli Aksesoris", use_container_width=True):
        ok, new_xp, msg = buy_accessory(st.session_state.xp, st.session_state.owned, item, cost)
        if ok:
            st.session_state.xp = new_xp
            st.session_state.equipped.append(item)
            st.rerun()
        else:
            st.error(msg)
    st.divider()
    st.subheader("🎒 Lemari (Pasang / Lepas)")
    if st.session_state.owned:
        eq_baru = [i for i in st.session_state.owned if st.checkbox(i, value=(i in st.session_state.equipped), key=f"c_{i}")]
        if eq_baru != st.session_state.equipped:
            st.session_state.equipped = eq_baru
            st.rerun()
    else:
        st.caption("Kosong. Selesaikan sesi belajar dulu!")

st.markdown("<h1 style='text-align:center; margin-bottom:2px;'>🧸 FocusPet Cozy</h1>", unsafe_allow_html=True)
st.info("📌 **Rumusan Masalah:** Aplikasi ini dibuat untuk **pelajar/siswa SMA** yang mengalami masalah **sulit menjaga fokus belajar dan menunda tugas**, dengan menggabungkan timer Pomodoro, perencana target belajar, dan sistem reward *Study Buddy*.")

tab1, tab2, tab3 = st.tabs(["⏱️ Timer & Study Buddy", "📝 Kelola Target (CRUD)", "📊 Dashboard & Ekspor"])

with tab1:
    buddy = st.selectbox("Pilih Teman Belajarmu:", list(BUDDIES.keys()))
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(f'<div class="cozy-card" style="text-align:center;">{draw_cozy_pet(buddy, st.session_state.equipped, st.session_state.running)}</div>', unsafe_allow_html=True)
    with col2:
        badges = "".join([f"<span style='background:#475569; color:#f8fafc; padding:4px 11px; border-radius:12px; margin:2px; font-size:12px; display:inline-block;'>{i}</span>" for i in st.session_state.equipped]) or "<span style='color:#94a3b8; font-size:13px;'>Belum ada aksesoris</span>"
        st.markdown(f'<div class="cozy-card"><h3 style="margin:0;">{buddy}</h3><p style="font-style:italic; color:#cbd5e1; margin:10px 0;">"{BUDDIES[buddy]}"</p><b>Dipakai:</b><br>{badges}</div>', unsafe_allow_html=True)

    st.divider()
    daftar_belum = [t["judul"] for t in st.session_state.tasks if t["status"] == "Belum Selesai"]
    tc1, tc2 = st.columns(2)
    with tc1:
        pilih_daftar = st.selectbox("📋 Ambil dari Daftar Target:", ["(Ketik Target Sendiri)"] + daftar_belum)
    with tc2:
        ketik_bebas = st.text_input("✍️ Atau Tulis Target Belajar Bebas:", placeholder="Contoh: Latihan UTBK Matematika...")

    pilihan_tugas = ketik_bebas.strip() if ketik_bebas.strip() else (pilih_daftar if pilih_daftar != "(Ketik Target Sendiri)" else "Sesi Belajar Fokus")

    cd1, cd2 = st.columns([1.6, 1])
    with cd1:
        dur = st.selectbox("Pilih Durasi:", list(DURATIONS.keys()))
        sec, rew = DURATIONS[dur]
    with cd2:
        st.metric("Hadiah Sesi", f"+{rew} XP")

    b1, b2 = st.columns(2)
    if b1.button("▶️ Mulai Fokus", type="primary", use_container_width=True):
        st.session_state.running = True
        st.rerun()
    if b2.button("⏹️ Stop / Reset", use_container_width=True):
        st.session_state.running = False
        st.rerun()

    t_box, p_bar = st.empty(), st.empty()
    if st.session_state.running:
        for r in range(sec, -1, -1):
            if not st.session_state.running:
                break
            m, s = divmod(r, 60)
            t_box.markdown(f'<div class="timer-box"><div style="color:#fbbf24; font-weight:700; font-size:12px;">SEDANG FOKUS</div><div style="font-family:monospace; font-size:74px; font-weight:800;">{m:02d}:{s:02d}</div><div>🎯 {pilihan_tugas}</div></div>', unsafe_allow_html=True)
            p_bar.progress((sec - r) / sec)
            time.sleep(1)
        if st.session_state.running:
            st.session_state.running = False
            st.session_state.xp += rew
            st.session_state.total_xp += rew
            for t in st.session_state.tasks:
                if t["judul"] == pilihan_tugas:
                    t["status"] = "Selesai"
            st.balloons()
            st.rerun()
    else:
        mi, si = divmod(sec, 60)
        t_box.markdown(f'<div class="timer-box"><div style="color:#94a3b8; font-weight:700; font-size:12px;">SIAP MULAI</div><div style="font-family:monospace; font-size:74px; font-weight:800;">{mi:02d}:{si:02d}</div><div>🎯 Target: {pilihan_tugas}</div></div>', unsafe_allow_html=True)

with tab2:
    st.subheader("➕ Tambah Target Belajar")
    with st.form("form_tambah", clear_on_submit=True):
        f_judul = st.text_input("Judul Target:")
        fc1, fc2, fc3 = st.columns(3)
        f_mapel = fc1.text_input("Mapel:", value="Matematika")
        f_dur = fc2.number_input("Durasi (menit):", min_value=-10, max_value=180, value=25)
        f_prio = fc3.selectbox("Prioritas:", ["Tinggi", "Sedang", "Rendah"])
        if st.form_submit_button("Simpan Target"):
            ok, msg = add_task(st.session_state.tasks, f_judul, f_mapel, f_dur, f_prio)
            if ok:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)

    st.divider()
    st.subheader("🔍 Cari & Filter Daftar Target")
    sc1, sc2, sc3 = st.columns(3)
    kw = sc1.text_input("Cari Judul / Mapel:")
    st_f = sc2.selectbox("Status:", ["Semua", "Belum Selesai", "Selesai"])
    pr_f = sc3.selectbox("Prioritas:", ["Semua", "Tinggi", "Sedang", "Rendah"])
    hasil = filter_tasks(st.session_state.tasks, kw, st_f, pr_f)
    if hasil:
        st.dataframe(hasil, use_container_width=True, hide_index=True)
    else:
        st.warning("Data tidak ditemukan.")

    st.divider()
    st.subheader("✏️ Edit atau Hapus Target")
    if st.session_state.tasks:
        pid = st.selectbox("Pilih ID:", [t["id"] for t in st.session_state.tasks], format_func=lambda x: next(f"#{t['id']} - {t['judul']}" for t in st.session_state.tasks if t["id"] == x))
        akt = next(t for t in st.session_state.tasks if t["id"] == pid)
        ec1, ec2 = st.columns(2)
        e_judul = ec1.text_input("Ubah Judul:", value=akt["judul"])
        e_mapel = ec2.text_input("Ubah Mapel:", value=akt["mapel"])
        ec3, ec4, ec5 = st.columns(3)
        e_dur = ec3.number_input("Ubah Durasi:", min_value=-5, max_value=180, value=akt["durasi_menit"])
        e_prio = ec4.selectbox("Ubah Prioritas:", ["Tinggi", "Sedang", "Rendah"], index=["Tinggi", "Sedang", "Rendah"].index(akt["prioritas"]))
        e_stat = ec5.selectbox("Ubah Status:", ["Belum Selesai", "Selesai"], index=["Belum Selesai", "Selesai"].index(akt["status"]))
        ub1, ub2 = st.columns(2)
        if ub1.button("💾 Simpan Perubahan", use_container_width=True):
            ok, msg = update_task(st.session_state.tasks, pid, e_judul, e_mapel, e_dur, e_prio, e_stat)
            if ok:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)
        if ub2.button("🗑️ Hapus Target", use_container_width=True):
            delete_task(st.session_state.tasks, pid)
            st.rerun()

with tab3:
    stats = get_summary_stats(st.session_state.tasks)
    st.subheader("📊 Ringkasan Produktivitas Belajar")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Target", stats["total_tugas"])
    m2.metric("Selesai", stats["selesai"])
    m3.metric("Belum Selesai", stats["belum_selesai"])
    m4.metric("Menit Fokus", f"{stats['total_menit_selesai']} mnt")
    st.divider()
    st.subheader("📈 Grafik Durasi Belajar per Mata Pelajaran")
    if stats["menit_per_mapel"]:
        st.bar_chart(stats["menit_per_mapel"])
    st.divider()
    st.download_button("📥 Unduh Laporan Belajar (.json)", export_tasks_to_json(st.session_state.tasks), "laporan_focuspet.json", "application/json", use_container_width=True)
