# --- 1. Parent Class ---
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return self.gaji_pokok

# --- 2. Child Class: Manager ---
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        # Menggunakan super() untuk inisialisasi atribut parent
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    # Override method info_gaji()
    def info_gaji(self):
        return self.gaji_pokok + self.tunjangan

# --- 3. Child Class: Programmer ---
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        # Menggunakan super() untuk inisialisasi atribut parent
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    # Override method info_gaji()
    def info_gaji(self):
        return self.gaji_pokok + self.bonus

# --- 4. Class Composition: Departemen ---
class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []  # Composition: List of objects

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Daftar Karyawan Departemen {self.nama_departemen} ===")
        for kar in self.daftar_karyawan:
            # Menerapkan Polimorfisme / Duck Typing
            # Memanggil info_gaji() tanpa peduli objek itu Manager atau Programmer
            print(f"Nama: {kar.nama:<10} | Total Gaji: Rp {kar.info_gaji():,}")
        print("=" * 50)

# --- 5. Instansiasi Object ---
# a. Buat 2 Manager dan 2 Programmer
m1 = Manager("Budi Santoso", 10000000, 5000000)
m2 = Manager("Siti Aminah", 12000000, 6000000)
p1 = Programmer("Andi Wijaya", 8000000, 2000000)
p2 = Programmer("Rina Melati", 8500000, 2500000)

# b. Tambahkan ke dalam departemen
dept_tech = Departemen("Teknologi Informasi")
dept_tech.tambah_karyawan(m1)
dept_tech.tambah_karyawan(m2)
dept_tech.tambah_karyawan(p1)
dept_tech.tambah_karyawan(p2)

# c. Tampilkan info gaji semua karyawan
dept_tech.tampilkan_karyawan()