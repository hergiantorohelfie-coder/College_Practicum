# a. Buat dua class berbeda (Laptop, Smartphone) dengan method nyalakan()
class Laptop:
    def nyalakan(self):
        return "Laptop menyala: Sistem Operasi Booting..."

class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala: Layar utama terbuka..."

# b. Buat fungsi tes_nyala(obj) yang memanggil method nyalakan()
def tes_nyala(obj):
    print(obj.nyalakan())

# c. Demonstrasi duck typing dengan memanggil fungsi tersebut untuk kedua objek
laptop_ku = Laptop()
hp_ku = Smartphone()

tes_nyala(laptop_ku)
tes_nyala(hp_ku)