# --- Kode Awal (Contoh) ---
class Mesin:
    def __init__(self, jenis):
        self.jenis = jenis

    def hidupkan(self):
        return f"Mesin {self.jenis} hidup"

class Mobil:
    def __init__(self, merk, mesin):
        self.merk = merk
        self.mesin = mesin # Composition

    def info(self):
        return f"Mobil {self.merk} dengan {self.mesin.hidupkan()}"

# Instansiasi
mesin = Mesin("Bensin")
mobil = Mobil("Honda", mesin)
print(mobil.info())

print("-" * 40)

# --- Jawaban Latihan a, b, c ---

# a. Buat class Penulis dengan atribut nama.
class Penulis:
    def __init__(self, nama):
        self.nama = nama

# b. Buat class Buku yang memiliki Penulis (composition).
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis # Composition

    def info(self):
        # c. Mengakses data penulis dari objek buku
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"

# Instansiasi objek baru
penulis1 = Penulis("Andrea Hirata")
buku1 = Buku("Laskar Pelangi", penulis1)

# Demonstrasi pemanggilan
print(buku1.info())
print(f"Akses langsung atribut: {buku1.penulis.nama}")