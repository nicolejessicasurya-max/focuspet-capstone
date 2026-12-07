import json

def get_initial_data():
    return [
        {"id": 1, "mapel": "Matematika", "tugas": "Latihan Soal Turunan Fungsi", "durasi": 25, "xp": 100, "status": "Selesai"},
        {"id": 2, "mapel": "Bahasa Inggris", "tugas": "Membaca Teks Analytical Exposition", "durasi": 25, "xp": 100, "status": "Selesai"},
        {"id": 3, "mapel": "Fisika", "tugas": "Rangkuman Hukum Newton", "durasi": 45, "xp": 200, "status": "Selesai"},
        {"id": 4, "mapel": "Informatika", "tugas": "Merancang Logika Python Streamlit", "durasi": 45, "xp": 200, "status": "Selesai"},
        {"id": 5, "mapel": "Kimia", "tugas": "Menghafal Tabel Periodik Golongan A", "durasi": 10, "xp": 40, "status": "Selesai"},
        {"id": 6, "mapel": "Biologi", "tugas": "Gambar Struktur Sel Hewan", "durasi": 25, "xp": 100, "status": "Selesai"},
        {"id": 7, "mapel": "Sejarah", "tugas": "Timeline Kemerdekaan Indonesia", "durasi": 10, "xp": 40, "status": "Selesai"},
        {"id": 8, "mapel": "Ekonomi", "tugas": "Latihan Jurnal Umum Akuntansi", "durasi": 25, "xp": 100, "status": "Selesai"},
        {"id": 9, "mapel": "Geografi", "tugas": "Analisis Lapisan Atmosfer", "durasi": 10, "xp": 40, "status": "Belum Selesai"},
        {"id": 10, "mapel": "Bahasa Indonesia", "tugas": "Menulis Teks Editorial", "durasi": 25, "xp": 100, "status": "Belum Selesai"}
    ]

def validasi_input(mapel, tugas, durasi):
    if not mapel.strip() or not tugas.strip():
        return False, "Mata pelajaran dan target belajar tidak boleh kosong!"
    if durasi <= 0:
        return False, "Durasi belajar harus lebih dari 0 menit!"
    return True, ""

def tambah_target(data, mapel, tugas, durasi, xp, status="Selesai"):
    id_baru = max([item["id"] for item in data], default=0) + 1
    data.append({
        "id": id_baru,
        "mapel": mapel.strip(),
        "tugas": tugas.strip(),
        "durasi": int(durasi),
        "xp": int(xp),
        "status": status
    })
    return data

def ubah_target(data, item_id, tugas_baru, status_baru):
    for item in data:
        if item["id"] == item_id:
            item["tugas"] = tugas_baru.strip()
            item["status"] = status_baru
            break
    return data

def hapus_target(data, item_id):
    return [item for item in data if item["id"] != item_id]

def cari_dan_filter(data, keyword, filter_status):
    hasil = []
    kw = keyword.strip().lower()
    for item in data:
        cocok_kata = (kw in item["mapel"].lower()) or (kw in item["tugas"].lower())
        cocok_status = (filter_status == "Semua") or (item["status"] == filter_status)
        if cocok_kata and cocok_status:
            hasil.append(item)
    return hasil

def hitung_xp_dan_statistik(data):
    total_menit = sum(i["durasi"] for i in data if i["status"] == "Selesai")
    total_xp = sum(i["xp"] for i in data if i["status"] == "Selesai")
    mapel_menit = {}
    for i in data:
        if i["status"] == "Selesai":
            mapel_menit[i["mapel"]] = mapel_menit.get(i["mapel"], 0) + i["durasi"]
    return total_menit, total_xp, mapel_menit

def export_ke_json(data):
    return json.dumps(data, indent=2, ensure_ascii=False)
