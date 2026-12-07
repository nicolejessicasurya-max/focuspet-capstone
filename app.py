def draw_cozy_pet(key, eq, study):
    if "Beruang" in key:
        base = '<circle cx="62" cy="44" r="16" fill="#8c5c3c"/><circle cx="62" cy="44" r="8" fill="#d6b49c"/><circle cx="138" cy="44" r="16" fill="#8c5c3c"/><circle cx="138" cy="44" r="8" fill="#d6b49c"/><path d="M 66 172 L 66 205 Q 66 216 79 216 Q 92 216 92 205 L 92 172 Z" fill="#7f5233"/><path d="M 108 172 L 108 205 Q 108 216 121 216 Q 134 216 134 205 L 134 172 Z" fill="#7f5233"/><rect x="58" y="110" width="84" height="84" rx="40" fill="#9c6644"/><ellipse cx="100" cy="154" rx="28" ry="30" fill="#ebd9c8"/><path d="M 64 118 C 44 126, 40 156, 52 170 C 59 177, 68 171, 66 158 C 64 146, 65 134, 70 126" fill="#8c5c3c" stroke="#6e4429" stroke-width="1.5"/><path d="M 136 118 C 156 126, 160 156, 148 170 C 141 177, 132 171, 134 158 C 136 146, 135 134, 130 126" fill="#8c5c3c" stroke="#6e4429" stroke-width="1.5"/><ellipse cx="100" cy="84" rx="52" ry="45" fill="#9c6644"/><ellipse cx="68" cy="92" rx="9" ry="5" fill="#d98a7c" opacity="0.55"/><ellipse cx="132" cy="92" rx="9" ry="5" fill="#d98a7c" opacity="0.55"/><ellipse cx="100" cy="94" rx="18" ry="14" fill="#ebd9c8"/><circle cx="80" cy="82" r="4.5" fill="#291d18"/><circle cx="120" cy="82" r="4.5" fill="#291d18"/><ellipse cx="100" cy="89" rx="6" ry="4.5" fill="#3b261d"/><path d="M 100 93 L 100 99 M 93 98 Q 100 103 107 98" fill="none" stroke="#3b261d" stroke-width="2.2" stroke-linecap="round"/>'
        ex_off, ey, hr, hy, ny, nw = 20, 82, 53, 39, 125, 68
    elif "Kucing" in key:
        base = '<path d="M 136 196 Q 168 192 162 166" fill="none" stroke="#ea8c3a" stroke-width="13" stroke-linecap="round"/><path d="M 148 193 Q 152 186 156 190 M 158 182 Q 162 175 165 179" fill="none" stroke="#b45309" stroke-width="3.5" stroke-linecap="round"/><polygon points="56,74 46,20 88,48" fill="#f6ad55" stroke="#dd6b20" stroke-width="2"/><polygon points="144,74 154,20 112,48" fill="#f6ad55" stroke="#dd6b20" stroke-width="2"/><polygon points="60,68 53,32 82,50" fill="#fed7aa"/><polygon points="140,68 147,32 118,50" fill="#fed7aa"/><ellipse cx="100" cy="160" rx="46" ry="46" fill="#f6ad55"/><path d="M 78 124 Q 100 176 122 124 Z" fill="#fffaf0"/><path d="M 56 146 Q 68 150 72 155 M 54 160 Q 67 164 71 169 M 56 174 Q 68 177 72 181" stroke="#c05621" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M 144 146 Q 132 150 128 155 M 146 160 Q 133 164 129 169 M 144 174 Q 132 177 128 181" stroke="#c05621" stroke-width="4" stroke-linecap="round" fill="none"/><rect x="76" y="154" width="20" height="52" rx="10" fill="#fbd38d" stroke="#dd6b20" stroke-width="1.5"/><rect x="104" y="154" width="20" height="52" rx="10" fill="#fbd38d" stroke="#dd6b20" stroke-width="1.5"/><path d="M 78 168 L 92 170 M 78 180 L 92 182 M 108 168 L 122 170 M 108 180 L 122 182" stroke="#c05621" stroke-width="3" stroke-linecap="round"/><ellipse cx="101" cy="83" rx="49" ry="43" fill="#f6ad55"/><ellipse cx="92" cy="95" rx="13" ry="9.5" fill="#fffaf0"/><ellipse cx="112" cy="95" rx="13" ry="9.5" fill="#fffaf0"/><ellipse cx="102" cy="103" rx="11" ry="6" fill="#fffaf0"/><path d="M 91 44 L 95 59 L 101 51 L 107 59 L 111 44" fill="none" stroke="#c05621" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M 53 81 L 67 84 M 55 90 L 67 90 M 149 81 L 135 84 M 147 90 L 135 90" stroke="#c05621" stroke-width="2.8" stroke-linecap="round"/><circle cx="81" cy="80" r="10.5" fill="#84a955" stroke="#5c4728" stroke-width="1.5"/><circle cx="122" cy="80" r="10.5" fill="#eab308" stroke="#5c4728" stroke-width="1.5"/><ellipse cx="82.5" cy="80" rx="5" ry="6.5" fill="#1c1917"/><ellipse cx="123.5" cy="80" rx="5" ry="6.5" fill="#1c1917"/><circle cx="79" cy="76.5" r="3.2" fill="#ffffff"/><circle cx="120" cy="76.5" r="3.2" fill="#ffffff"/><circle cx="85" cy="83" r="1.5" fill="#ffffff"/><circle cx="126" cy="83" r="1.5" fill="#ffffff"/><polygon points="98,90 106,90 102,95" fill="#fb7185"/><path d="M 94 98 Q 98 103 102 98 Q 106 103 110 98" fill="none" stroke="#78350f" stroke-width="2.2" stroke-linecap="round"/><path d="M 42 93 L 72 95 M 42 100 L 72 99 M 160 93 L 130 95 M 160 100 L 130 99" stroke="#ffffff" stroke-width="1.7"/>'
        ex_off, ey, hr, hy, ny, nw = 20.5, 80, 50, 40, 125, 66
    else:
        base = '<path d="M 56 185 Q 26 168 36 142" fill="none" stroke="#1c1917" stroke-width="14" stroke-linecap="round"/><circle cx="36" cy="142" r="7" fill="#fafaf9"/><ellipse cx="48" cy="88" rx="14" ry="28" transform="rotate(14 48 88)" fill="#1c1917"/><ellipse cx="152" cy="88" rx="14" ry="28" transform="rotate(-14 152 88)" fill="#1c1917"/><rect x="68" y="170" width="22" height="44" rx="11" fill="#b45309"/><rect x="110" y="170" width="22" height="44" rx="11" fill="#b45309"/><rect x="68" y="200" width="22" height="14" rx="7" fill="#fafaf9"/><rect x="110" y="200" width="22" height="14" rx="7" fill="#fafaf9"/><ellipse cx="100" cy="158" rx="44" ry="40" fill="#1c1917"/><path d="M 78 126 Q 100 185 122 126 Z" fill="#fafaf9"/><circle cx="100" cy="84" r="46" fill="#1c1917"/><ellipse cx="75" cy="95" rx="12" ry="10" fill="#b45309"/><ellipse cx="125" cy="95" rx="12" ry="10" fill="#b45309"/><rect x="94" y="42" width="12" height="44" rx="6" fill="#fafaf9"/><ellipse cx="100" cy="97" rx="18" ry="14" fill="#fafaf9"/><circle cx="83" cy="70" r="3.5" fill="#d97706"/><circle cx="117" cy="70" r="3.5" fill="#d97706"/><circle cx="81" cy="81" r="5" fill="#09090b"/><circle cx="119" cy="81" r="5" fill="#09090b"/><circle cx="82.5" cy="79.5" r="1.8" fill="#fff"/><circle cx="120.5" cy="79.5" r="1.8" fill="#fff"/><ellipse cx="100" cy="91" rx="6" ry="4.5" fill="#09090b"/><path d="M 94 102 Q 100 115 106 102 Z" fill="#fda4af"/>'
        ex_off, ey, hr, hy, ny, nw = 19, 81, 47, 38, 125, 58

    hp = f'<path d="M {100-hr} {ey+4} A {hr} {hr} 0 0 1 {100+hr} {ey+4}" fill="none" stroke="#d6ccc2" stroke-width="6" stroke-linecap="round"/><rect x="{100-hr-6}" y="{ey-10}" width="12" height="26" rx="6" fill="#e3d5ca" stroke="#a8a29e" stroke-width="2"/><rect x="{100+hr-6}" y="{ey-10}" width="12" height="26" rx="6" fill="#e3d5ca" stroke="#a8a29e" stroke-width="2"/>' if "🎧 Headphone Beige" in eq else ""
    hat = f'<ellipse cx="102" cy="{hy}" rx="{int(hr*0.64)}" ry="11" transform="rotate(-9 102 {hy})" fill="#78350f" stroke="#451a03" stroke-width="1.5"/><path d="M 102 {hy-10} Q 105 {hy-15} 109 {hy-13}" fill="none" stroke="#451a03" stroke-width="2.5" stroke-linecap="round"/>' if "🧢 Topi Baret Cokelat" in eq else ""
    lx, rx = 100 - ex_off, 100 + ex_off
    gl = f'<circle cx="{lx}" cy="{ey}" r="12.5" fill="rgba(255,255,255,0.18)" stroke="#78350f" stroke-width="2.3"/><circle cx="{rx}" cy="{ey}" r="12.5" fill="rgba(255,255,255,0.18)" stroke="#78350f" stroke-width="2.3"/><line x1="{lx+12.5}" y1="{ey}" x2="{rx-12.5}" y2="{ey}" stroke="#78350f" stroke-width="2.3"/>' if "👓 Kacamata Baca Tipis" in eq else ""
    sc = f'<rect x="{100 - nw//2}" y="{ny}" width="{nw}" height="14" rx="7" fill="#e3d5ca" stroke="#bfa89e" stroke-width="1.5"/><rect x="{100 + nw//2 - 20}" y="{ny+10}" width="14" height="28" rx="5" fill="#d5bdaf"/>' if "🧣 Syal Rajut Hangat" in eq else ""
    by = ny + 6
    bow = f'<polygon points="86,{by-6} 100,{by} 86,{by+6}" fill="#f5ebe0"/><polygon points="114,{by-6} 100,{by} 114,{by+6}" fill="#f5ebe0"/><circle cx="100" cy="{by}" r="3.5" fill="#d5bdaf"/>' if "🎀 Pita Leher Krem" in eq else ""
    bk = '<rect x="74" y="156" width="52" height="34" rx="4" fill="#fefae0" stroke="#ccd5ae" stroke-width="2"/><line x1="100" y1="156" x2="100" y2="190" stroke="#ccd5ae" stroke-width="2"/>' if ("📔 Buku Catatan Kecil" in eq or study) else ""

    return f'<div class="pet-wrap"><svg width="195" height="215" viewBox="0 0 200 225">{base}{hp}{hat}{gl}{sc}{bow}{bk}</svg></div>'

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

for k, v in [("tasks", get_initial_tasks()), ("xp", 120), ("total_xp", 120), ("owned", ["👓 Kacamata Baca Tipis"]), ("equipped", ["👓 Kacamata Baca Tipis"]), ("running", False)]:
    if k not in st.session_state:
        st.session_state[k] = v

BUDDIES = {
    "🐻 Beruang Cokelat (Koko)": "Halo! Koko siap nemenin kamu belajar pelan-pelan sampai selesai.",
    "🐱 Kucing Oyen (Mochi)": "Meow~ Mochi duduk manis di sini nemenin kamu fokus ya!",
    "🐶 Anjing Bernese (Bruno)": "Guk! Bruno senang banget kalau diajak belajar bareng kamu!",
}
SHOP = {"👓 Kacamata Baca Tipis": 20, "🎀 Pita Leher Krem": 30, "🧣 Syal Rajut Hangat": 40, "🎧 Headphone Beige": 50, "🧢 Topi Baret Cokelat": 70, "📔 Buku Catatan Kecil": 90}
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
    pilihan_tugas = st.selectbox("🎯 Target Belajar Aktif:", ["(Sesi Belajar Bebas)"] + daftar_belum)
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
        t_box.markdown(f'<div class="timer-box"><div style="color:#94a3b8; font-weight:700; font-size:12px;">SIAP MULAI</div><div style="font-family:monospace; font-size:74px; font-weight:800;">{mi:02d}:{si:02d}</div><div>Tekan Mulai Fokus untuk kumpulkan XP</div></div>', unsafe_allow_html=True)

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
            st.success(msg) if ok else st.error(msg)
            if ok: st.rerun()

    st.divider()
    st.subheader("🔍 Cari & Filter Daftar Target")
    sc1, sc2, sc3 = st.columns(3)
    kw = sc1.text_input("Cari Judul / Mapel:")
    st_f = sc2.selectbox("Status:", ["Semua", "Belum Selesai", "Selesai"])
    pr_f = sc3.selectbox("Prioritas:", ["Semua", "Tinggi", "Sedang", "Rendah"])
    hasil = filter_tasks(st.session_state.tasks, kw, st_f, pr_f)
    st.dataframe(hasil, use_container_width=True, hide_index=True) if hasil else st.warning("Data tidak ditemukan.")

    st.divider()
    st.subheader("✏️ Edit atau Hapus Target")
    if st.session_state.tasks:
        pid = st.selectbox("Pilih ID:", [t["id"] for t in st.session_state.tasks], format_func=lambda x: next(f"#{t['id']} - {t['judul']}" for t in st.session_state.tasks if t["id"] == x))
        akt = next(t for t in st.session_state.tasks if t["id"] == pid)
        ec1, ec2 = st.columns(2)
        ej = ec1.text_input("Ubah Judul:", value=akt["judul"])
        em = ec2.text_input("Ubah Mapel:", value=akt["mapel"])
        ec3, ec4, ec5 = st.columns(3)
        ed = ec3.number_input("Ubah Durasi:", min_value=-5, max_value=180, value=akt["durasi_menit"])
        ep = ec4.selectbox("Ubah Prioritas:", ["Tinggi", "Sedang", "Rendah"], index=["Tinggi", "Sedang", "Rendah"].index(akt["prioritas"]))
        es = ec5.selectbox("Ubah Status:", ["Belum Selesai", "Selesai"], index=["Belum Selesai", "Selesai"].index(akt["status"]))
        ub1, ub2 = st.columns(2)
        if ub1.button("💾 Simpan Perubahan", use_container_width=True):
            ok, msg = update_task(st.session_state.tasks, pid, ej, em, ed, ep, es)
            st.success(msg) if ok else st.error(msg)
            if ok: st.rerun()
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
