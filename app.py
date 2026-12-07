import streamlit as st
import time
from pets import draw_cozy_pet
from logic import (
    get_initial_data, validasi_input, tambah_target,
    ubah_target, hapus_target, cari_dan_filter,
    hitung_xp_dan_statistik, export_ke_json
)

st.set_page_config(page_title="FocusPet Cozy Studio", page_icon="🧸", layout="centered")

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

for k, v in [
    ("data_belajar", get_initial_data()),
    ("xp_spent", 0),
    ("owned", []),
    ("equipped", []),
    ("running", False)
]:
    if k not in st.session_state:
        st.session_state[k] = v

total_menit, total_xp_earned, mapel_menit = hitung_xp_dan_statistik(st.session_state.data_belajar)
saldo_xp = max(0, total_xp_earned - st.session_state.xp_spent)

BUDDIES = {
    "🐻 Beruang Cokelat (Koko)": "Halo! Koko siap nemenin kamu belajar pelan-pelan sampai selesai.",
    "🐱 Kucing Oyen (Mochi)": "Meow~ Mochi siap nemenin kamu belajar dengan penuh semangat!",
    "🐶 Anjing Bernese (Bruno)": "Guk! Bruno senang banget kalau diajak belajar bareng kamu!"
}

SHOP = {
    "👓 Kacamata Baca Tipis": 20,
    "🕶️ Kacamata Hitam Keren": 25,
    "🎀 Pita Leher Hitam": 30,
    "🧣 Syal Rajut Merah": 40,
    "🎧 Headphone Beige": 50,
    "🧢 Topi Baret Cokelat": 70
}

DURATIONS = {
    "⚡ Mode Uji Coba (5 Detik)": (5, 25, 50),
    "🟢 Sesi Singkat (10 Menit)": (600, 10, 40),
    "🟡 Pomodoro (25 Menit)": (1500, 25, 100),
    "🔴 Maraton (45 Menit)": (2700, 45, 200)
}

with st.sidebar:
    st.markdown("## 🧸 Toko & Lemari Cozy")
    c1, c2 = st.columns(2)
    c1.metric("✨ Saldo XP", saldo_xp)
    c2.metric("🌱 Level", f"Lv. {(total_xp_earned // 100) + 1}")
    st.divider()
    item = st.selectbox("Pilih Aksesoris:", list(SHOP.keys()))
    cost = SHOP[item]
    st.progress(min(saldo_xp / cost, 1.0), text=f"Harga: {cost} XP")
    if st.button("🛍️ Beli Aksesoris", use_container_width=True):
        if item in st.session_state.owned:
            st.warning("Sudah ada di lemari!")
        elif saldo_xp >= cost:
            st.session_state.xp_spent += cost
            st.session_state.owned.append(item)
            st.session_state.equipped.append(item)
            st.rerun()
        else:
            st.error(f"XP kurang {cost - saldo_xp} lagi!")
    st.divider()
    st.subheader("🎒 Lemari (Pasang / Lepas)")
    if st.session_state.owned:
        eq_baru = [i for i in st.session_state.owned if st.checkbox(i, value=(i in st.session_state.equipped), key=f"c_{i}")]
        if eq_baru != st.session_state.equipped:
            st.session_state.equipped = eq_baru
            st.rerun()
    else:
        st.caption("Kosong. Beli aksesoris dulu di atas!")

st.markdown("<h1 style='text-align:center; margin-bottom:4px;'>🧸 FocusPet Cozy</h1>", unsafe_allow_html=True)
st.info("**Rumusan Masalah:** Aplikasi ini dibuat untuk **pelajar/siswa SMA** yang mengalami masalah **sulit menjaga fokus belajar dan sering menunda tugas**, dengan menggabungkan timer Pomodoro, perencana target belajar (CRUD), dan sistem gamifikasi merawat *Study Buddy* virtual.")

tab1, tab2, tab3 = st.tabs(["⏱️ Timer & Study Buddy", "📝 Perencana Target (CRUD)", "📊 Statistik & Grafik"])

with tab1:
    buddy = st.selectbox("Pilih Teman Belajarmu:", list(BUDDIES.keys()))
    col1, col2 = st.columns([1, 1.2])
    with col1:
        st.markdown(f'<div class="cozy-card" style="text-align:center;">{draw_cozy_pet(buddy, st.session_state.equipped)}</div>', unsafe_allow_html=True)
    with col2:
        badges = "".join([f"<span style='background:#475569; color:#f8fafc; padding:4px 11px; border-radius:12px; margin:2px; font-size:12px; display:inline-block;'>{i}</span>" for i in st.session_state.equipped]) or "<span style='color:#94a3b8; font-size:13px;'>Belum ada aksesoris dipakai</span>"
        st.markdown(f'<div class="cozy-card"><h3 style="margin:0;">{buddy}</h3><p style="font-style:italic; color:#cbd5e1; margin:10px 0;">"{BUDDIES[buddy]}"</p><b>Dipakai:</b><br>{badges}</div>', unsafe_allow_html=True)

    st.divider()
    c_in1, c_in2 = st.columns(2)
    with c_in1:
        mapel_in = st.text_input("📚 Mata Pelajaran:", placeholder="Contoh: Matematika")
    with c_in2:
        task_in = st.text_input("🎯 Target Belajar:", placeholder="Contoh: Latihan Soal Bab 3")

    cd1, cd2 = st.columns([1.6, 1])
    with cd1:
        dur = st.selectbox("Pilih Durasi:", list(DURATIONS.keys()))
        sec, menit_catat, rew = DURATIONS[dur]
    with cd2:
        st.metric("Hadiah", f"+{rew} XP")

    b1, b2 = st.columns(2)
    if b1.button("▶️ Mulai Fokus", type="primary", use_container_width=True):
        ok, err = validasi_input(mapel_in, task_in, menit_catat)
        if not ok:
            st.error(err)
        else:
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
            t_box.markdown(f'<div class="timer-box"><div style="color:#fbbf24; font-weight:700; font-size:12px;">SEDANG FOKUS</div><div style="font-family:monospace; font-size:74px; font-weight:800;">{m:02d}:{s:02d}</div><div>🎯 {mapel_in}: {task_in}</div></div>', unsafe_allow_html=True)
            p_bar.progress((sec - r) / sec)
            time.sleep(1)
        if st.session_state.running:
            st.session_state.running = False
            st.session_state.data_belajar = tambah_target(st.session_state.data_belajar, mapel_in, task_in, menit_catat, rew, "Selesai")
            st.balloons()
            st.rerun()
    else:
        mi, si = divmod(sec, 60)
        t_box.markdown(f'<div class="timer-box"><div style="color:#94a3b8; font-weight:700; font-size:12px;">SIAP MULAI</div><div style="font-family:monospace; font-size:74px; font-weight:800;">{mi:02d}:{si:02d}</div><div>Isi Mapel & Target lalu tekan Mulai Fokus</div></div>', unsafe_allow_html=True)

with tab2:
    st.subheader("📋 Daftar & Perencana Target Belajar (CRUD)")
    cf1, cf2 = st.columns([2, 1])
    with cf1:
        kw = st.text_input("🔍 Cari Mapel / Target (Case-Insensitive):", placeholder="Ketik kata kunci...")
    with cf2:
        f_stat = st.selectbox("Filter Status:", ["Semua", "Selesai", "Belum Selesai"])

    hasil_filter = cari_dan_filter(st.session_state.data_belajar, kw, f_stat)
    if hasil_filter:
        st.dataframe(hasil_filter, use_container_width=True, hide_index=True)
    else:
        st.warning("Target belajar tidak ditemukan untuk kata kunci/filter tersebut.")

    st.divider()
    col_add, col_edit = st.columns(2)
    with col_add:
        st.markdown("#### ➕ Tambah Target Baru")
        m_baru = st.text_input("Mapel:", key="m_add")
        t_baru = st.text_input("Target Belajar:", key="t_add")
        d_baru = st.number_input("Durasi (Menit):", min_value=5, max_value=180, value=25)
        if st.button("Simpan Target"):
            ok, err = validasi_input(m_baru, t_baru, d_baru)
            if not ok:
                st.error(err)
            else:
                st.session_state.data_belajar = tambah_target(st.session_state.data_belajar, m_baru, t_baru, d_baru, d_baru * 4, "Belum Selesai")
                st.success("Target berhasil ditambahkan!")
                st.rerun()

    with col_edit:
        st.markdown("#### ✏️ Edit / Hapus Target")
        if st.session_state.data_belajar:
            opsi_id = {f"#{x['id']} - {x['mapel']} ({x['tugas']})": x for x in st.session_state.data_belajar}
            pilih_str = st.selectbox("Pilih Target:", list(opsi_id.keys()))
            item_terpilih = opsi_id[pilih_str]
            tugas_edit = st.text_input("Ubah Nama Target:", value=item_terpilih["tugas"])
            stat_edit = st.selectbox("Status:", ["Selesai", "Belum Selesai"], index=0 if item_terpilih["status"] == "Selesai" else 1)
            ce1, ce2 = st.columns(2)
            if ce1.button("💾 Update"):
                if not tugas_edit.strip():
                    st.error("Nama target tidak boleh kosong!")
                else:
                    st.session_state.data_belajar = ubah_target(st.session_state.data_belajar, item_terpilih["id"], tugas_edit, stat_edit)
                    st.rerun()
            if ce2.button("🗑️ Hapus"):
                st.session_state.data_belajar = hapus_target(st.session_state.data_belajar, item_terpilih["id"])
                st.rerun()

with tab3:
    st.subheader("📊 Statistik & Grafik Belajar")
    m1, m2, m3 = st.columns(3)
    m1.metric("⏱️ Total Waktu Fokus", f"{total_menit} Menit")
    m2.metric("✨ Total XP Terkumpul", f"{total_xp_earned} XP")
    selesai_cnt = sum(1 for x in st.session_state.data_belajar if x["status"] == "Selesai")
    m3.metric("✅ Target Selesai", f"{selesai_cnt} / {len(st.session_state.data_belajar)}")

    st.divider()
    if mapel_menit:
        st.markdown("#### 📈 Grafik Durasi Belajar per Mata Pelajaran (Menit)")
        st.bar_chart(mapel_menit)

    json_str = export_ke_json(st.session_state.data_belajar)
    st.download_button("📥 Ekspor Data Belajar (.JSON)", data=json_str, file_name="focuspet_data.json", mime="application/json")
