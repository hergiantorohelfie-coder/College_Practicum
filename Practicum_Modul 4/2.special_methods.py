class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    # --- Jawaban Praktik b: Menambahkan method __len__ ---
    def __len__(self):
        return len(self.nama)

    # --- Jawaban Praktik c: Menambahkan method __eq__ ---
    def __eq__(self, other):
        # Mengecek apakah nilai objek saat ini sama dengan nilai objek lain
        return self.nilai == other.nilai

    def __lt__(self, other):
        return self.nilai < other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, factor):
        return self.nilai * factor


# ==========================================
# BAGIAN PENGUJIAN (Praktik a & d)
# ==========================================

print("--- a. Contoh Penggunaan Bawaan ---")
a = Mahasiswa("Budi", 80)
b = Mahasiswa("Ani", 90)

print(a)
print(b)

if b > a:
    print(f"{b.nama} memiliki nilai lebih tinggi")
    
print(f"Total nilai: ", a + b)
print(f"Nilai Ani x 2 =", b * 2)


print("\n--- d. Pengujian Lanjutan ---")
# Membuat objek tambahan untuk menguji __eq__
c = Mahasiswa("Citra", 80) 
d = Mahasiswa("Dodi", 95)

# 1. Representasi string (print(obj))
print("1. Representasi String:")
print(c)
print(d)

# 2. Perbandingan kesetaraan nilai menggunakan ==
print("\n2. Perbandingan Kesetaraan (==):")
print(f"Apakah nilai {a.nama} sama dengan {c.nama}? {a == c}") # True, karena 80 == 80
print(f"Apakah nilai {a.nama} sama dengan {b.nama}? {a == b}") # False, karena 80 != 90

# 3. Operasi matematika (m1 + m2) dan (m1 * 2)
print("\n3. Operasi Matematika:")
print(f"Hasil penjumlahan nilai {c.nama} + {d.nama} = {c + d}")
print(f"Hasil perkalian nilai {c.nama} * 2 = {c * 2}")

# 4. Mengurutkan tanpa __lt__ menggunakan lambda
print("\n4. Pengurutan dengan lambda:")
list_mahasiswa = [b, d, a, c] # List berisi objek (Ani=90, Dodi=95, Budi=80, Citra=80)
print("Sebelum diurutkan:")
for m in list_mahasiswa:
    print(f"- {m.nama} ({m.nilai})")

# Mengurutkan berdasarkan atribut .nilai
list_terurut = sorted(list_mahasiswa, key=lambda x: x.nilai)

print("\nSesudah diurutkan (Ascending):")
for m in list_terurut:
    print(f"- {m.nama} ({m.nilai})")