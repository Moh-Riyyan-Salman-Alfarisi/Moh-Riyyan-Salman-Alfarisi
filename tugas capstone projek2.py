mobil_list = [
    {"id": 1, "nama": "Avanza", "harga": 300000, "status": "Tersedia", "tanggal_sewa": None, "lama_sewa": 0},
    {"id": 2, "nama": "Innova", "harga": 500000, "status": "Tersedia", "tanggal_sewa": None, "lama_sewa": 0},
    {"id": 3, "nama": "Fortuner", "harga": 800000, "status": "Tersedia", "tanggal_sewa": None, "lama_sewa": 0},
    {"id": 4, "nama": "Xenia", "harga": 250000, "status": "Tidak Tersedia", "tanggal_sewa": None, "lama_sewa": 0},
    {"id": 5, "nama": "Brio", "harga": 200000, "status": "Tidak Tersedia", "tanggal_sewa": None, "lama_sewa": 0}
]

# ================= CREATE =================
def create_mobil():
    id = int(input("Masukkan ID: "))

    # Validasi ID unik
    for mobil in mobil_list:
        if mobil["id"] == id:
            print("ID sudah digunakan!")
            return

    nama = input("Masukkan Nama Mobil: ")
    harga = int(input("Masukkan Harga: "))

    mobil = {
        "id": id,
        "nama": nama,
        "harga": harga,
        "status": "Tersedia",
        "tanggal_sewa": None,
        "lama_sewa": 0
    }

    mobil_list.append(mobil)
    print("Mobil berhasil ditambahkan ke garasi!")

# ================= READ =================
def read_mobil():
    print("\n===== Daftar Mobil MAJU JAYA =====")

    for mobil in mobil_list:
        tanggal = mobil["tanggal_sewa"] if mobil["tanggal_sewa"] else "-"
        lama = mobil["lama_sewa"] if mobil["lama_sewa"] else "-"

        print(f"""
ID: {mobil['id']}
Nama: {mobil['nama']}
Harga per Hari: Rp {mobil['harga']}
Status: {mobil['status']}
Tanggal Sewa: {tanggal}
Lama Sewa: {lama} hari
---------------------------
""")

# ================= UPDATE =================
def update_mobil():
    id = int(input("Masukkan ID mobil: "))

    for mobil in mobil_list:
        if mobil["id"] == id:
            print("\n1. Mobil sedang Disewa")
            print("2. Mobil ada di garasi")
            print("3. Mobil sedang Perbaikan")
            pilihan = input("Pilih opsi: ")

            if pilihan == "1":
                # Cegah sewa jika bukan tersedia
                if mobil["status"] != "Tersedia":
                    print("Mobil tidak bisa disewa karena statusnya:", mobil["status"])
                    return

                tanggal = input("Masukkan tanggal sewa (dd-mm-yyyy): ")
                durasi = int(input("Masukkan durasi sewa (hari): "))

                mobil["status"] = "Disewa"
                mobil["tanggal_sewa"] = tanggal
                mobil["lama_sewa"] = durasi

                total = mobil["harga"] * durasi

                print("Mobil berhasil disewa.")
                print(f"Total biaya: Rp {total}")

            elif pilihan == "2":
                mobil["status"] = "Tersedia"
                mobil["tanggal_sewa"] = None
                mobil["lama_sewa"] = 0
                print("Mobil tersedia di garasi.")

            elif pilihan == "3":
                mobil["status"] = "Perbaikan"
                mobil["tanggal_sewa"] = None
                mobil["lama_sewa"] = 0
                print("Mobil sedang dalam perbaikan.")

            else:
                print("Pilihan tidak valid.")

            return

    print("Mobil tidak ditemukan.")

# ================= DELETE =================
def delete_mobil():
    id = int(input("Masukkan ID mobil: "))

    for mobil in mobil_list:
        if mobil["id"] == id:
            mobil_list.remove(mobil)
            print("Mobil berhasil dihapus!")
            return

    print("Mobil tidak ditemukan.")

# ================= MENU =================
def menu():
    while True:
        print("\n=== RENTAL MOBIL MAJU JAYA ===")
        print("1. Create")
        print("2. Read")
        print("3. Update")
        print("4. Delete")
        print("5. Exit")

        pilihan = input("Silahkan Pilih menu: ")

        if pilihan == "1":
            create_mobil()
        elif pilihan == "2":
            read_mobil()
        elif pilihan == "3":
            update_mobil()
        elif pilihan == "4":
            delete_mobil()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan Rental Mobil Maju Jaya.")
            print("Sampai jumpa... Have a nice day!")
            break
        else:
            print("Pilihan tidak valid.")

menu()





        





  



