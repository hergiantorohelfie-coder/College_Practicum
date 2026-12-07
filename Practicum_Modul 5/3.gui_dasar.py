import tkinter as tk
from tkinter import messagebox

# a. Membuat aplikasi GUI dengan 3 komponen: Label, Entry, dan Button
class AplikasiGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi GUI Sederhana")
        self.root.geometry("380x280")

        # 1. Label
        self.label = tk.Label(root, text="Selamat Datang di Aplikasi GUI", font=("Arial", 12))
        self.label.pack(pady=10)

        # 2. Entry
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=10)
        self.entry.insert(0, "Masukkan Nama Anda") # Teks default

        # 3. Button untuk Sapa (Praktik b)
        self.btn_sapa = tk.Button(root, text="Sapa", command=self.tampilkan_sapa)
        self.btn_sapa.pack(pady=5)

        # --- JAWABAN C: Button untuk menghapus isi Entry ---
        self.btn_hapus = tk.Button(root, text="Hapus Isi", command=self.hapus_entry)
        self.btn_hapus.pack(pady=5)

        # 4. Button Keluar
        self.btn_exit = tk.Button(root, text="Keluar", command=root.quit)
        self.btn_exit.pack(pady=5)

    # --- JAWABAN B: Fungsi menampilkan isi Entry di messagebox ---
    def tampilkan_sapa(self):
        nama = self.entry.get()
        # Validasi jika entry kosong atau masih berisi teks default
        if nama == "" or nama == "Masukkan Nama Anda":
            messagebox.showwarning("Peringatan", "Masukkan nama terlebih dahulu!")
        else:
            messagebox.showinfo("Sapaan", f"Halo, {nama}")

    # --- JAWABAN C: Fungsi untuk menghapus isi Entry ---
    def hapus_entry(self):
        # Menghapus teks dari indeks 0 sampai akhir (END)
        self.entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUI(root)
    root.mainloop()