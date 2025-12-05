from datetime import datetime

paket = [
    {"id": 1, "nama": "Pantai Bali", "lokasi": "bali", "kapasitas": 20, "harga": 500000, "kuota": 5,
     "fasilitas": ["Hotel", "Transport", "Makan"]},
    {"id": 2, "nama": "Pantai Senggigi", "lokasi": "lombok", "kapasitas": 30, "harga": 400000, "kuota": 10,
     "fasilitas": ["Penginapan", "Guide"]},
]

booking = []
akun_user = {"admin": "admin"}


def garis():
    print("════════════════════════════════════════════")


def input_angka(pesan):
    while True:
        try:
            return int(input(pesan))
        except:
            print("-> Input harus angka!")


def validasi_tanggal():
    while True:
        hari = input_angka("• Masukkan tanggal (1-31): ")
        bulan = input_angka("• Masukkan bulan (1-12): ")
        tahun = input_angka("• Masukkan tahun (>=2024): ")

        if tahun < 2024 or bulan < 1 or bulan > 12 or hari < 1 or hari > 31:
            print("-> Tanggal tidak valid!")
            continue

        try:
            tanggal = datetime(tahun, bulan, hari)
            return tanggal
        except:
            print("-> Tanggal tidak valid!")


def hitung_harga(harga, jumlah, tanggal):
    if tanggal.weekday() <= 4:
        return harga * jumlah * 0.9
    return harga * jumlah


def paket_duplikat(nama):
    for p in paket:
        if p["nama"] == nama.lower():
            return True
    return False


def generate_id(data):
    return len(data) + 1


def rapatkan_id(data):
    for i, d in enumerate(data):
        d["id"] = i + 1


def booking_sama(pelanggan, paket_id, tanggal):
    for b in booking:
        if b["pelanggan"] == pelanggan and b["paket"] == paket_id and b["tanggal"] == tanggal:
            return True
    return False


def sisa_kuota(paket_id, tanggal):
    total = 0
    for b in booking:
        if b["paket"] == paket_id and b["tanggal"] == tanggal:
            total += b["jumlah"]
    return total


def tambah_paket():
    garis()
    print("| TAMBAH PAKET WISATA |")
    garis()

    nama = input("Nama destinasi: ").lower()
    if paket_duplikat(nama):
        print("-> Paket sudah ada!")
        return

    lokasi = input("Lokasi: ")
    kapasitas = input_angka("Kapasitas: ")
    harga = input_angka("Harga: ")
    kuota = input_angka("Kuota maksimal pemesanan: ")

    fasilitas = []
    print("Masukkan fasilitas (ketik 'stop' untuk selesai):")
    while True:
        f = input("• ")
        if f.lower() == "stop":
            break
        fasilitas.append(f)

    paket.append({
        "id": generate_id(paket),
        "nama": nama,
        "lokasi": lokasi,
        "kapasitas": kapasitas,
        "harga": harga,
        "kuota": kuota,
        "fasilitas": fasilitas
    })

    print(" Paket berhasil ditambahkan!")


def lihat_paket():
    garis()
    print("| DAFTAR PAKET WISATA |")
    garis()

    if not paket:
        print("Tidak ada paket.")
        return

    for p in paket:
        print(f"[{p['id']}] {p['nama'].upper()} - {p['lokasi']}")
        print(f"  Kapasitas : {p['kapasitas']}")
        print(f"  Harga     : {p['harga']}")
        print(f"  Kuota     : {p['kuota']}")
        print(f"  Fasilitas : {', '.join(p['fasilitas'])}")
        print("────────────────────────────")


def edit_paket():
    lihat_paket()
    if not paket:
        return

    pilih = input_angka("ID paket: ")
    if pilih < 1 or pilih > len(paket):
        print("-> ID tidak ditemukan.")
        return

    p = paket[pilih - 1]

    print("(Kosongkan bila tidak mengubah)")
    nama = input("Nama baru: ")
    lokasi = input("Lokasi baru: ")
    kap = input("Kapasitas baru: ")
    harga = input("Harga baru: ")
    kuota = input("Kuota baru: ")

    if nama: p["nama"] = nama.lower()
    if lokasi: p["lokasi"] = lokasi
    if kap: p["kapasitas"] = int(kap)
    if harga: p["harga"] = int(harga)
    if kuota: p["kuota"] = int(kuota)

    print(" Paket berhasil diedit!")


def hapus_paket():
    lihat_paket()
    if not paket:
        return

    pilih = input_angka("ID paket: ")
    if pilih < 1 or pilih > len(paket):
        print("-> ID tidak valid.")
        return

    paket.pop(pilih - 1)
    rapatkan_id(paket)
    print(" Paket berhasil dihapus!")


def cari_paket():
    kata = input("Cari nama/lokasi: ").lower()
    hasil = []

    for p in paket:
        if kata in p["nama"] or kata in p["lokasi"].lower():
            hasil.append(p)

    if not hasil:
        print("-> Tidak ditemukan.")
        return

    print("Hasil pencarian:")
    for h in hasil:
        print(f"- {h['id']}. {h['nama']} ({h['lokasi']})")


def tambah_booking(pelanggan):
    garis()
    print("| TAMBAH BOOKING |")
    garis()

    lihat_paket()

    pilih = input_angka("Pilih ID paket: ")
    if pilih < 1 or pilih > len(paket):
        print("-> Paket tidak ditemukan.")
        return

    p = paket[pilih - 1]
    jumlah = input_angka("Jumlah pemesanan: ")

    tanggal = validasi_tanggal()
    tgl_str = tanggal.strftime("%Y-%m-%d")

    if booking_sama(pelanggan, pilih, tgl_str):
        print("-> Sudah ada booking di tanggal itu!")
        return

    if jumlah + sisa_kuota(pilih, tgl_str) > p["kuota"]:
        print("-> Melebihi kuota!")
        return

    total = hitung_harga(p["harga"], jumlah, tanggal)

    booking.append({
        "id": generate_id(booking),
        "pelanggan": pelanggan,
        "paket": pilih,
        "jumlah": jumlah,
        "tanggal": tgl_str,
        "total": total,
        "status": "Menunggu"
    })

    print(" Booking berhasil!")


def lihat_booking(admin=False, pelanggan=""):
    garis()
    print("| DATA BOOKING |")
    garis()

    if not booking:
        print("Tidak ada booking.")
        return

    for b in booking:
        if admin or b["pelanggan"] == pelanggan:
            print(f"[{b['id']}] {b['pelanggan']} | Paket {b['paket']} | "
                  f"Jumlah {b['jumlah']} | {b['tanggal']} | Total {b['total']} | Status: {b['status']}")
            print("────────────────────────────")


def edit_booking():
    lihat_booking(admin=True)
    if not booking:
        return

    pilih = input_angka("ID booking: ")
    if pilih < 1 or pilih > len(booking):
        print("-> ID tidak valid.")
        return

    b = booking[pilih - 1]

    jumlah = input("Jumlah baru: ")
    if jumlah:
        b["jumlah"] = int(jumlah)

    print("Tanggal baru:")
    tanggal = validasi_tanggal()
    b["tanggal"] = tanggal.strftime("%Y-%m-%d")

    print("\nPilih status:")
    print("1. Menunggu")
    print("2. Dikonfirmasi")
    print("3. Selesai")
    print("4. Dibatalkan")
    pilih_status = input_angka("-> ")

    status_map = {1: "Menunggu", 2: "Dikonfirmasi", 3: "Selesai", 4: "Dibatalkan"}
    if pilih_status in status_map:
        b["status"] = status_map[pilih_status]

    print(" Booking berhasil diedit!")


def hapus_booking(admin=False, pelanggan=""):
    lihat_booking(admin, pelanggan)
    if not booking:
        return

    pilih = input_angka("ID booking: ")
    if pilih < 1 or pilih > len(booking):
        print("-> ID tidak valid.")
        return

    if not admin and booking[pilih - 1]["pelanggan"] != pelanggan:
        print("-> Tidak bisa hapus booking orang lain!")
        return

    booking.pop(pilih - 1)
    rapatkan_id(booking)
    print(" Booking dihapus!")


def cari_booking():
    kata = input("Cari nama/lokasi: ").lower()
    for b in booking:
        p = paket[b["paket"] - 1]
        if kata in b["pelanggan"] or kata in p["lokasi"]:
            print(f"[{b['id']}] {b['pelanggan']} - {p['nama']} - {b['tanggal']}")


def ringkasan_kuota():
    if not booking:
        print("Belum ada booking.")
        return

    garis()
    print("| RINGKASAN KUOTA PER TANGGAL |")
    garis()

    tanggal_unik = []
    for b in booking:
        if b["tanggal"] not in tanggal_unik:
            tanggal_unik.append(b["tanggal"])

    for tgl in tanggal_unik:
        print(f"\nTanggal: {tgl}")
        print("------------------------")

        for p in paket:
            total = 0
            for b in booking:
                if b["paket"] == p["id"] and b["tanggal"] == tgl:
                    total += b["jumlah"]

            sisa = p["kuota"] - total

            print(f"Paket {p['nama']} -> Booking: {total} | Sisa Kuota: {sisa}/{p['kuota']}")


def menu_admin():
    while True:
        garis()
        print("| MENU ADMIN |")
        garis()
        print("1. Tambah paket")
        print("2. Lihat paket")
        print("3. Edit paket")
        print("4. Hapus paket")
        print("5. Cari paket")
        print("6. Lihat booking")
        print("7. Edit booking")
        print("8. Hapus booking")
        print("9. Cari booking")
        print("10. Ringkasan kuota")
        print("0. Logout")

        pilih = input("-> ")

        if pilih == "1": tambah_paket()
        elif pilih == "2": lihat_paket()
        elif pilih == "3": edit_paket()
        elif pilih == "4": hapus_paket()
        elif pilih == "5": cari_paket()
        elif pilih == "6": lihat_booking(admin=True)
        elif pilih == "7": edit_booking()
        elif pilih == "8": hapus_booking(admin=True)
        elif pilih == "9": cari_booking()
        elif pilih == "10": ringkasan_kuota()
        elif pilih == "0": break
        else:
            print("-> Pilihan salah!")


def menu_user(username):
    while True:
        garis()
        print(f"| MENU USER ({username}) |")
        garis()
        print("1. Tambah booking")
        print("2. Lihat booking saya")
        print("3. Hapus booking")
        print("0. Logout")

        pilih = input("-> ")

        if pilih == "1": tambah_booking(username)
        elif pilih == "2": lihat_booking(False, username)
        elif pilih == "3": hapus_booking(False, username)
        elif pilih == "0": break
        else:
            print("-> Pilihan salah!")


def login():
    garis()
    print("| LOGIN SISTEM WISATA |")
    garis()

    user = input("Username: ")
    pw = input("Password: ")

    if user == "admin" and pw == "admin":
        menu_admin()
        return

    if user in akun_user:
        if akun_user[user] == pw:
            menu_user(user)
        else:
            print("-> Password salah!")
    else:
        print("Akun belum terdaftar. Membuat akun baru...")
        akun_user[user] = pw
        print(" Akun dibuat! Silakan login ulang.")


while True:
    login()
