# Custom Exception bawaan awal
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass

# --- Jawaban b: Custom exception UmurTerlaluMudaError ---
class UmurTerlaluMudaError(Exception):
    """Kesalahan jika umur kurang dari 5 tahun."""
    pass

# --- Jawaban c: Custom exception UmurTerlaluTuaError ---
class UmurTerlaluTuaError(Exception):
    """Kesalahan jika umur lebih dari 100 tahun."""
    pass

# --- Jawaban e: Custom exception AkunTidakDiizinkanError ---
class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur tidak memenuhi syarat pendaftaran akun."""
    pass

# Modifikasi fungsi set_umur (Jawaban b & c)
def set_umur(u):
    if u < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    # b. Validasi umur < 5
    if u < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda, minimal 5 tahun.")
    # c. Validasi umur maksimal 100
    if u > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua, maksimal 100 tahun.")
    
    return u

# --- Jawaban e: Fungsi baru daftar_akun ---
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran akun ditolak: Minimal berumur 18 tahun.")
    return "Pendaftaran akun berhasil!"

# --- Jawaban d: Loop hingga input valid ---
if __name__ == "__main__":
    print("--- Program Validasi Umur ---")
    
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur_valid = set_umur(u)
            
        except ValueError:
            print("Input harus berupa bilangan bulat!\n")
        except (UmurTidakValidError, UmurTerlaluMudaError, UmurTerlaluTuaError) as e:
            print(f"Error: {e}\n")
        else:
            print(f"Umur berhasil disimpan: {umur_valid}")
            
            # Uji fungsi daftar_akun setelah umur valid
            try:
                pesan_sukses = daftar_akun(umur_valid)
                print(pesan_sukses)
            except AkunTidakDiizinkanError as e:
                print(f"Info: {e}")
            
            # Keluar dari loop jika input umur sudah valid dan diproses
            break 