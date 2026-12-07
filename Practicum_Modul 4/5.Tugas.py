from abc import ABC, abstractmethod

# ==========================================
# 4. Custom Exception
# ==========================================
class PoinTidakValidError(Exception):
    """Exception yang dilempar jika poin kurang dari 0"""
    pass

# ==========================================
# 1. Abstraction
# ==========================================
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass

class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        self.poin = poin

    def akses(self):
        return f"{self.nama} memiliki akses sebagai Member."

    # ==========================================
    # 2. Special Methods
    # ==========================================
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    def __add__(self, other):
        # Menjumlahkan poin dari dua objek Member
        return self.poin + other.poin

    def __len__(self):
        # Mengembalikan panjang string dari atribut nama
        return len(self.nama)

# ==========================================
# 5. Eksekusi Program & Pengujian
# ==========================================
if __name__ == "__main__":
    print("=== PROGRAM MEMBER OOP ===")
    
    # Objek 1 (Data Valid)
    m1 = Member("Andi", 150)
    print(f"[Dibuat] {m1}")

    # 3. Exception Handling & 4. Custom Exception (Input dari user)
    print("\n--- Form Pendaftaran Member Baru ---")
    nama_input = input("Masukkan nama member 2: ")
    
    # Loop agar program meminta input ulang jika terjadi error
    while True:
        try:
            poin_str = input("Masukkan poin member 2: ")
            
            # Cek input kosong
            if poin_str.strip() == "":
                raise ValueError("Input tidak boleh kosong!")
                
            poin_input = int(poin_str) # Akan memicu ValueError jika bukan angka
            
            # Cek poin negatif (Custom Exception)
            if poin_input < 0:
                raise PoinTidakValidError("Poin tidak boleh kurang dari 0 (negatif)!")
            
            # Jika lolos semua validasi, buat objek m2
            m2 = Member(nama_input, poin_input)
            break # Keluar dari loop
            
        except ValueError as ve:
            print(f"Error (ValueError): {ve}. Silakan masukkan angka bulat.")
        except PoinTidakValidError as pe:
            print(f"Error (PoinTidakValidError): {pe}")
            
    # Menampilkan hasil pengujian
    print("\n=== HASIL PENGUJIAN ===")
    print(f"Objek 1 -> {m1}")
    print(f"Objek 2 -> {m2}")
    
    print("\n--- Uji Special Methods ---")
    # Uji __add__
    total_poin = m1 + m2
    print(f"Total Poin (m1 + m2)  : {total_poin}")
    
    # Uji __len__
    print(f"Panjang nama m1       : {len(m1)}")
    print(f"Panjang nama m2       : {len(m2)}")
    
    print("\n--- Uji Method Abstrak ---")
    print(m1.akses())
    print(m2.akses())