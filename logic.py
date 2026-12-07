import json


def get_initial_tasks():
    """Mengembalikan minimal 10 data awal realistis target belajar siswa."""
    return [
        {"id": 1, "judul": "Latihan Soal Limit Fungsi", "mapel": "Matematika", "durasi_menit": 25, "prioritas": "Tinggi", "status": "Selesai", "xp": 100},
        {"id": 2, "judul": "Rangkum Sistem Peredaran Darah", "mapel": "Biologi", "durasi_menit": 25, "prioritas": "Sedang", "status": "Belum Selesai", "xp": 100},
        {"id": 3, "judul": "Hafalan Kosakata Tenses", "mapel": "Bahasa Inggris", "durasi_menit": 15, "prioritas": "Rendah", "status": "Selesai", "xp": 60},
        {"id": 4, "judul": "Kerjakan LKS Hukum Newton", "mapel": "Fisika", "durasi_menit": 45, "prioritas": "Tinggi", "status": "Belum Selesai", "xp": 200},
        {"id": 5, "judul": "Analisis Teks Editorial", "mapel": "Bahasa Indonesia", "durasi_menit": 20, "prioritas": "Sedang", "status": "Selesai", "xp": 80},
        {"id": 6, "judul": "Latihan Reaksi Redoks", "mapel": "Kimia", "durasi_menit": 30, "prioritas": "Tinggi", "status": "Belum Selesai", "xp": 120},
        {"id": 7, "judul": "Peta Konsep Perang Dunia II", "mapel": "Sejarah", "durasi_menit": 20, "prioritas": "Rendah", "status": "Selesai", "xp": 80},
        {"id": 8, "judul": "Praktik Coding Dasar Python", "mapel": "Informatika", "durasi_menit": 45, "prioritas": "Tinggi", "status": "Selesai", "xp": 200},
        {"id": 9, "judul": "Hitung Elastisitas Permintaan", "mapel": "Ekonomi", "durasi_menit": 25, "prioritas": "Sedang", "status": "Belum Selesai", "xp": 100},
        {"id": 10, "judul": "Baca Peta Topografi Indonesia", "mapel": "Geografi", "durasi_menit": 15, "prioritas": "Rendah", "status": "Belum Selesai", "xp": 60},
    ]


def calculate_xp_reward(durasi_menit, prioritas="Sedang"):
    """Logika Utama 1: Menghitung perolehan XP berdasarkan durasi dan tingkat prioritas."""
    if durasi_menit <= 0:
        return 0
    base_xp = durasi_menit * 4
    bonus = 20 if prioritas == "Tinggi" else (10 if prioritas == "Sedang" else 0)
    return int(base_xp + bonus)


def add_task(tasks, judul, mapel, durasi_menit, prioritas):
    """CRUD (Create) + Validasi Input: Menambah target belajar baru."""
    if not judul or not judul.strip():
        return False, "Judul target belajar tidak boleh kosong!"
    if not mapel or not mapel.strip():
        return False, "Mata pelajaran tidak boleh kosong!"
    if durasi_menit <= 0:
        return False, "Durasi belajar harus lebih dari 0 menit!"

    new_id = max([t["id"] for t in tasks], default=0) + 1
    xp_reward = calculate_xp_reward(durasi_menit, prioritas)
    new_item = {
        "id": new_id,
        "judul": judul.strip(),
        "mapel": mapel.strip(),
        "durasi_menit": int(durasi_menit),
        "prioritas": prioritas,
        "status": "Belum Selesai",
        "xp": xp_reward,
    }
    tasks.append(new_item)
    return True, f"Target '{judul.strip()}' berhasil ditambahkan (+{xp_reward} XP)!"


def update_task(tasks, task_id, judul_baru, mapel_baru, durasi_baru, prioritas_baru, status_baru):
    """CRUD (Update) + Validasi Input: Mengubah data target belajar yang sudah ada."""
    if not judul_baru or not judul_baru.strip():
        return False, "Judul baru tidak boleh kosong!"
    if durasi_baru <= 0:
        return False, "Durasi belajar harus lebih dari 0 menit!"

    for t in tasks:
        if t["id"] == task_id:
            t["judul"] = judul_baru.strip()
            t["mapel"] = mapel_baru.strip()
            t["durasi_menit"] = int(durasi_baru)
            t["prioritas"] = prioritas_baru
            t["status"] = status_baru
            t["xp"] = calculate_xp_reward(durasi_baru, prioritas_baru)
            return True, f"Target ID #{task_id} berhasil diperbarui!"
    return False, "Data target tidak ditemukan."


def delete_task(tasks, task_id):
    """CRUD (Delete): Menghapus target belajar berdasarkan ID."""
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            removed = tasks.pop(i)
            return True, f"Target '{removed['judul']}' berhasil dihapus."
    return False, "Target yang ingin dihapus tidak ditemukan."


def filter_tasks(tasks, keyword="", status_filter="Semua", prioritas_filter="Semua"):
    """Pencarian & Filter (case-insensitive) berdasarkan judul/mapel, status, dan prioritas."""
    kw = keyword.strip().lower()
    hasil = []
    for t in tasks:
        match_kw = (kw in t["judul"].lower()) or (kw in t["mapel"].lower())
        match_status = (status_filter == "Semua") or (t["status"] == status_filter)
        match_prio = (prioritas_filter == "Semua") or (t["prioritas"] == prioritas_filter)
        if match_kw and match_status and match_prio:
            hasil.append(t)
    return hasil


def buy_accessory(saldo_xp, owned_list, item_name, item_cost):
    """Logika Utama 2: Validasi transaksi pembelian aksesoris Study Buddy dengan XP."""
    if item_name in owned_list:
        return False, saldo_xp, "Aksesoris ini sudah ada di lemari Study Buddy!"
    if saldo_xp < item_cost:
        kurang = item_cost - saldo_xp
        return False, saldo_xp, f"XP tidak cukup! Butuh {kurang} XP lagi dari sesi belajar."
    saldo_baru = saldo_xp - item_cost
    owned_list.append(item_name)
    return True, saldo_baru, f"Berhasil membeli {item_name}!"


def get_summary_stats(tasks):
    """Menghitung metrik dashboard dan data grafik durasi belajar per mata pelajaran."""
    total_tugas = len(tasks)
    selesai = sum(1 for t in tasks if t["status"] == "Selesai")
    total_menit = sum(t["durasi_menit"] for t in tasks if t["status"] == "Selesai")

    menit_per_mapel = {}
    for t in tasks:
        mapel = t["mapel"]
        menit_per_mapel[mapel] = menit_per_mapel.get(mapel, 0) + t["durasi_menit"]

    return {
        "total_tugas": total_tugas,
        "selesai": selesai,
        "belum_selesai": total_tugas - selesai,
        "total_menit_selesai": total_menit,
        "menit_per_mapel": menit_per_mapel,
    }


def export_tasks_to_json(tasks):
    """Mengubah daftar tugas menjadi string JSON untuk tombol unduh."""
    return json.dumps(tasks, indent=2, ensure_ascii=False)
