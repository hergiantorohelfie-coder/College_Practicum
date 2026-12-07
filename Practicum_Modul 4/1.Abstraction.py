from abc import ABC, abstractmethod
import math

# --- Kode Awal (Praktik a) ---
class Bentuk(ABC):
    @abstractmethod
    def luas(self):
        pass
    
class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari
        
    def luas(self):
        return math.pi * (self.jari_jari ** 2)
    
    def keliling(self):
        return 2 * math.pi * self.jari_jari
    
# --- Jawaban praktik d: Menambahkan parameter warna pada persegiPanajang
class PersegiPanjang(Bentuk):
    def __init__(self, panjang, lebar, warna):
        self.panjang = panjang
        self.lebar = lebar
        self.warna = warna # Atribut baru
        
    def luas(self):
        return self.panjang * self.lebar
    
    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    #Method tambahan untuk menampilkan info warna
    def info(self):
        return f"Perseg Panjang berwarna {self.warna}"
    
# --- Jawaban Praktik b: Menambahkan class Persegi ---
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi
    
    def luas(self):
        return self.sisi * self.sisi
    
    def keliling(self):
        return 4 * self.sisi


# ==========================================
# BAGIAN PENGUJIAN / EKSEKUSI
# ==========================================

print("--- Contoh Penggunaan (Praktik a & d) ---")
l = Lingkaran(5)
# Praktik d: Menambahkan argumen warna "Merah"
p = PersegiPanjang(4, 3, "Merah") 

print(f"Luas Lingkaran: {l.luas():.2f}")
print(f"Keliling Lingkaran: {l.keliling():.2f}")
print(f"Luas Persegi Panjang: {p.luas():.2f}")
print(f"Keliling Persegi Panjang: {p.keliling():.2f}")
# Menampilkan info warna (Praktik d)
print(p.info()) 


print("\n--- Pengujian Class Persegi (Praktik c) ---")
# Praktik c: Instansiasi objek Persegi dan tampilkan luas serta kelilingnya
sisi_persegi = 5
obj_persegi = Persegi(sisi_persegi)

print(f"Luas Persegi: {obj_persegi.luas():.2f}")
print(f"Keliling Persegi: {obj_persegi.keliling():.2f}")