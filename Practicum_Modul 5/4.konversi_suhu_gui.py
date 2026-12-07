import tkinter as tk
from tkinter import messagebox

# b. Gunakan class untuk mengorganisir komponen GUI
class AplikasiKonversiSuhu:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu: Celsius ke Fahrenheit")
        self.root.geometry("380x220")

        # 1. Label Input
        self.lbl_input = tk.Label(root, text="Masukkan Suhu (Celsius):", font=("Arial", 11))
        self.lbl_input.grid(row=0, column=0, padx=10, pady=15, sticky="w")

        # 2. Entry Input
        self.entry_suhu = tk.Entry(root, font=("Arial", 11))
        self.entry_suhu.grid(row=0, column=1, padx=10, pady=15)

        # 3. Button Konversi
        self.btn_konversi = tk.Button(root, text="Konversi ke Fahrenheit", font=("Arial", 10), bg="lightblue", command=self.proses_konversi)
        self.btn_konversi.grid(row=1, column=0, columnspan=2, pady=10)

        # 4. Label Hasil
        self.lbl_hasil = tk.Label(root, text="Hasil: -", font=("Arial", 12, "bold"))
        self.lbl_hasil.grid(row=2, column=0, columnspan=2, pady=15)

    def proses_konversi(self):
        # c. Tambahkan validasi input
        suhu_str = self.entry_suhu.get()
        
        try:
            # Mencoba mengubah input menjadi angka (float)
            celsius = float(suhu_str)
            
            # Rumus konversi: F = (C * 9/5) + 32
            fahrenheit = (celsius * 9/5) + 32
            
            # Menampilkan hasil dengan 2 angka di belakang koma
            self.lbl_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F", fg="green")
            
        except ValueError:
            # Jika input bukan angka atau kosong
            messagebox.showerror("Error Validasi", "Input tidak valid! Harap masukkan angka.")
            self.lbl_hasil.config(text="Hasil: -", fg="black")
            self.entry_suhu.delete(0, tk.END) # Menghapus isi entry agar user bisa input ulang

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKonversiSuhu(root)
    root.mainloop()