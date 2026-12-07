# --- Kode Awal (Contoh) ---
class Kendaraan:
    def __init__(self, merk, tahun):
        self.merk = merk
        self.tahun = tahun

    def info(self):
        return f"Kendaraan: {self.merk} ({self.tahun})"

class Mobil(Kendaraan):
    def __init__(self, merk, tahun, jumlah_pintu):
        super().__init__(merk, tahun)
        self.jumlah_pintu = jumlah_pintu

    def info(self):
        return f"Mobil: {self.merk}, {self.jumlah_pintu} pintu ({self.tahun})"

# --- Jawaban Latihan b, c, d, e ---

# b. Buat class Person dengan atribut nama dan umur
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Person: {self.nama}, {self.umur} tahun"

# c. Buat class Mahasiswa yang mewarisi Person, tambahkan atribut nim
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        # d. Gunakan super() untuk inisialisasi atribut dari parent class
        super().__init__(nama, umur)
        self.nim = nim

    # Override method info() untuk menampilkan data Mahasiswa
    def info(self):
        return f"Mahasiswa: {self.nama}, {self.umur} tahun, NIM: {self.nim}"

# --- Instansiasi dan Pemanggilan (Jawaban e) ---
# Instansiasi objek dari kode awal
k = Kendaraan("Yamaha", 2020)
m = Mobil("Toyota", 2022, 4)

# Instansiasi objek baru
p = Person("Andi", 35)
mhs = Mahasiswa("Budi", 20, "2301234")

# Memanggil method info()
print(k.info())
print(m.info())
print(p.info())
print(mhs.info())