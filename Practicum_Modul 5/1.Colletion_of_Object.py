# a. Buat class Buku dengan atribut: judul, penulis, tahun
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    # Method untuk menampilkan informasi buku
    def info(self):
        return f"Judul: {self.judul}, Penulis: {self.penulis}, Tahun: {self.tahun}"

# b. Buat list yang berisi 5 objek buku
daftar_buku = [
    Buku("Bumi Manusia", "Pramoedya Ananta Toer", 1980),
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Filosofi Teras", "Henry Manampiring", 2018),
    Buku("Cantik Itu Luka", "Eka Kurniawan", 2002),
    Buku("Bulan", "Tere Liye", 2015)
]

# c. Implementasikan fungsi untuk mencari buku berdasarkan penulis
def cari_buku_berdasarkan_penulis(daftar, nama_penulis):
    hasil = []
    for buku in daftar:
        # Menggunakan .lower() agar pencarian tidak case-sensitive (tidak peduli huruf besar/kecil)
        if buku.penulis.lower() == nama_penulis.lower():
            hasil.append(buku)
    return hasil

# d. Tampilkan hasil pencarian
print("=== UJI COBA PENCARIAN BUKU ===")

# Skenario 1: Penulis ditemukan
penulis_dicari1 = "Andrea Hirata"
hasil1 = cari_buku_berdasarkan_penulis(daftar_buku, penulis_dicari1)

print(f"\nMencari buku karya '{penulis_dicari1}':")
if hasil1:
    for buku in hasil1:
        print(f"- {buku.info()}")
else:
    print("Buku tidak ditemukan.")

# Skenario 2: Penulis tidak ditemukan
penulis_dicari2 = "J.K. Rowling"
hasil2 = cari_buku_berdasarkan_penulis(daftar_buku, penulis_dicari2)

print(f"\nMencari buku karya '{penulis_dicari2}':")
if hasil2:
    for buku in hasil2:
        print(f"- {buku.info()}")
else:
    print("Buku tidak ditemukan.")