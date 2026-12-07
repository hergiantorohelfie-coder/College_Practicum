# a. Buat class Pelanggan dengan atribut: id_pelanggan, nama, email
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"ID: {self.id_pelanggan} | Nama: {self.nama} | Email: {self.email}"

# b. Buat dictionary yang menyimpan objek pelanggan dengan id sebagai key
data_pelanggan = {}

# c. Implementasikan fungsi untuk menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(id_p, nama, email):
    if id_p in data_pelanggan:
        print(f"Gagal: Pelanggan dengan ID '{id_p}' sudah ada.")
    else:
        data_pelanggan[id_p] = Pelanggan(id_p, nama, email)
        print(f"Berhasil: Pelanggan '{nama}' ditambahkan.")

def hapus_pelanggan(id_p):
    if id_p in data_pelanggan:
        del data_pelanggan[id_p]
        print(f"Berhasil: Pelanggan dengan ID '{id_p}' telah dihapus.")
    else:
        print(f"Gagal: Pelanggan dengan ID '{id_p}' tidak ditemukan.")

def cari_pelanggan(id_p):
    if id_p in data_pelanggan:
        print(f"Ditemukan -> {data_pelanggan[id_p].info()}")
    else:
        print(f"Tidak ditemukan: Pelanggan dengan ID '{id_p}' tidak ada.")

# d. Tampilkan seluruh data pelanggan
def tampilkan_semua_pelanggan():
    print("\n=== DAFTAR SELURUH PELANGGAN ===")
    if not data_pelanggan:
        print("(Data kosong)")
    else:
        for id_p, pelanggan in data_pelanggan.items():
            print(pelanggan.info())
    print("================================\n")


# --- Bagian Pengujian (Eksekusi) ---
if __name__ == "__main__":
    print("--- Uji Tambah Pelanggan ---")
    tambah_pelanggan("P001", "Andi Wijaya", "andi@email.com")
    tambah_pelanggan("P002", "Budi Santoso", "budi@email.com")
    tambah_pelanggan("P003", "Citra Lestari", "citra@email.com")
    tambah_pelanggan("P001", "Andi Palsu", "palsu@email.com") # Uji ID duplikat

    # e. Capture hasil eksekusi
    tampilkan_semua_pelanggan()

    print("--- Uji Cari Pelanggan ---")
    cari_pelanggan("P002")
    cari_pelanggan("P999") # Uji cari ID yang tidak ada

    print("\n--- Uji Hapus Pelanggan ---")
    hapus_pelanggan("P001")
    hapus_pelanggan("P999") # Uji hapus ID yang tidak ada

    print("\n--- Daftar Akhir Setelah Penghapusan ---")
    tampilkan_semua_pelanggan()