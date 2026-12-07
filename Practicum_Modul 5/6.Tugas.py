import tkinter as tk
from tkinter import messagebox, ttk, simpledialog, filedialog

# 1. Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def info(self):
        return f"NIM: {self.nim} | Nama: {self.nama} | Jurusan: {self.jurusan} | IPK: {self.ipk}"

    def update_ipk(self, ipk_baru):
        self.ipk = ipk_baru


class AplikasiManajemenMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa")
        self.root.geometry("800x600")

        # 2. Collections: Dictionary untuk menyimpan objek (Key: NIM, Value: Objek Mahasiswa)
        self.data_mhs = {}

        self.setup_ui()
        self.update_treeview()

    def setup_ui(self):
        # --- 3a. Frame Input ---
        frame_input = tk.LabelFrame(self.root, text="Input Data Mahasiswa", padx=10, pady=10)
        frame_input.pack(fill="x", padx=10, pady=10)

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky="w", pady=2)
        self.entry_nim = tk.Entry(frame_input)
        self.entry_nim.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(frame_input, text="Nama:").grid(row=0, column=2, sticky="w", pady=2)
        self.entry_nama = tk.Entry(frame_input)
        self.entry_nama.grid(row=0, column=3, padx=5, pady=2)

        tk.Label(frame_input, text="Jurusan:").grid(row=1, column=0, sticky="w", pady=2)
        self.entry_jurusan = tk.Entry(frame_input)
        self.entry_jurusan.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(frame_input, text="IPK:").grid(row=1, column=2, sticky="w", pady=2)
        self.entry_ipk = tk.Entry(frame_input)
        self.entry_ipk.grid(row=1, column=3, padx=5, pady=2)

        # --- 3b. Frame Tombol Operasi ---
        frame_tombol = tk.Frame(self.root)
        frame_tombol.pack(fill="x", padx=10, pady=5)

        tk.Button(frame_tombol, text="Tambah (Create)", command=self.tambah_data, bg="lightgreen").pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Update IPK", command=self.update_data, bg="lightblue").pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Hapus (Delete)", command=self.hapus_data, bg="salmon").pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Bersihkan Form", command=self.bersihkan_form).pack(side="left", padx=5)

        # --- Fitur Pencarian & Filter ---
        frame_fitur = tk.Frame(self.root)
        frame_fitur.pack(fill="x", padx=10, pady=5)
        
        tk.Button(frame_fitur, text="Cari (NIM/Nama)", command=self.cari_data).pack(side="left", padx=5)
        tk.Button(frame_fitur, text="Filter Jurusan", command=self.filter_jurusan).pack(side="left", padx=5)
        tk.Button(frame_fitur, text="Tampilkan Semua", command=self.update_treeview).pack(side="left", padx=5)
        
        # --- Fitur Tambahan ---
        tk.Button(frame_fitur, text="Rata-rata IPK", command=self.hitung_rata_rata, bg="khaki").pack(side="right", padx=5)
        tk.Button(frame_fitur, text="IPK Tertinggi", command=self.ipk_tertinggi, bg="khaki").pack(side="right", padx=5)
        tk.Button(frame_fitur, text="Ekspor ke TXT", command=self.ekspor_data, bg="wheat").pack(side="right", padx=5)

        # --- 3c. Treeview untuk Menampilkan Data ---
        frame_tabel = tk.Frame(self.root)
        frame_tabel.pack(fill="both", expand=True, padx=10, pady=10)

        kolom = ("NIM", "Nama", "Jurusan", "IPK")
        self.tree = ttk.Treeview(frame_tabel, columns=kolom, show="headings")
        for col in kolom:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        self.tree.pack(side="left", fill="both", expand=True)
        
        scrollbar = ttk.Scrollbar(frame_tabel, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Bind event saat baris di Treeview diklik
        self.tree.bind("<<TreeviewSelect>>", self.pilih_data)

    # --- Method CRUD & Logika ---

    def tambah_data(self):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.entry_jurusan.get().strip()
        ipk_str = self.entry_ipk.get().strip()

        # Validasi Input
        if not (nim and nama and jurusan and ipk_str):
            messagebox.showwarning("Peringatan", "Semua field harus diisi!")
            return

        if nim in self.data_mhs:
            messagebox.showerror("Error", f"Mahasiswa dengan NIM {nim} sudah ada!")
            return

        try:
            ipk = float(ipk_str)
            if ipk < 0.0 or ipk > 4.0:
                raise ValueError("IPK harus antara 0.0 sampai 4.0")
        except ValueError as e:
            messagebox.showerror("Error Validasi", f"IPK tidak valid: {e}")
            return

        # Simpan ke Dictionary
        mhs_baru = Mahasiswa(nim, nama, jurusan, ipk)
        self.data_mhs[nim] = mhs_baru
        
        messagebox.showinfo("Sukses", "Data berhasil ditambahkan.")
        self.bersihkan_form()
        self.update_treeview()

    def update_data(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data di tabel terlebih dahulu!")
            return

        nim = self.tree.item(selected[0])['values'][0]
        ipk_str = self.entry_ipk.get().strip()

        try:
            ipk_baru = float(ipk_str)
            if ipk_baru < 0.0 or ipk_baru > 4.0:
                raise ValueError("IPK harus antara 0.0 sampai 4.0")
            
            # Memanggil method update_ipk dari class Mahasiswa
            self.data_mhs[nim].update_ipk(ipk_baru)
            messagebox.showinfo("Sukses", f"IPK NIM {nim} berhasil diupdate.")
            self.update_treeview()
            self.bersihkan_form()
        except ValueError as e:
            messagebox.showerror("Error", f"Input IPK tidak valid: {e}")

    def hapus_data(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih data yang ingin dihapus!")
            return

        nim = self.tree.item(selected[0])['values'][0]
        
        if messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus mahasiswa NIM {nim}?"):
            del self.data_mhs[nim] # Hapus dari Dictionary
            self.update_treeview()
            self.bersihkan_form()
            messagebox.showinfo("Sukses", "Data berhasil dihapus.")

    def update_treeview(self, data_custom=None):
        # Membersihkan tabel
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        # Menentukan data yang akan ditampilkan
        data_tampil = data_custom if data_custom is not None else self.data_mhs
        
        for mhs in data_tampil.values():
            self.tree.insert("", "end", values=(mhs.nim, mhs.nama, mhs.jurusan, mhs.ipk))

    def pilih_data(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.bersihkan_form()
            self.entry_nim.insert(0, values[0])
            self.entry_nama.insert(0, values[1])
            self.entry_jurusan.insert(0, values[2])
            self.entry_ipk.insert(0, values[3])
            
            # Kunci NIM agar tidak bisa diubah saat update
            self.entry_nim.config(state="disabled")

    def bersihkan_form(self):
        self.entry_nim.config(state="normal")
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.entry_jurusan.delete(0, tk.END)
        self.entry_ipk.delete(0, tk.END)

    # --- Method Fitur Pencarian & Filter ---
    def cari_data(self):
        keyword = simpledialog.askstring("Cari Data", "Masukkan NIM atau Nama:")
        if keyword:
            keyword = keyword.lower()
            hasil = {k: v for k, v in self.data_mhs.items() 
                     if keyword in v.nim.lower() or keyword in v.nama.lower()}
            self.update_treeview(hasil)

    def filter_jurusan(self):
        jurusan = simpledialog.askstring("Filter Jurusan", "Masukkan nama jurusan:")
        if jurusan:
            hasil = {k: v for k, v in self.data_mhs.items() 
                     if jurusan.lower() in v.jurusan.lower()}
            self.update_treeview(hasil)

    # --- Method Fitur Tambahan ---
    def hitung_rata_rata(self):
        if not self.data_mhs:
            messagebox.showinfo("Info", "Belum ada data mahasiswa.")
            return
        
        total_ipk = sum(mhs.ipk for mhs in self.data_mhs.values())
        rata_rata = total_ipk / len(self.data_mhs)
        messagebox.showinfo("Statistik", f"Rata-rata IPK seluruh mahasiswa: {rata_rata:.2f}")

    def ipk_tertinggi(self):
        if not self.data_mhs:
            messagebox.showinfo("Info", "Belum ada data mahasiswa.")
            return
            
        mhs_tertinggi = max(self.data_mhs.values(), key=lambda x: x.ipk)
        messagebox.showinfo("Statistik", f"Mahasiswa dengan IPK Tertinggi:\n{mhs_tertinggi.info()}")

    def ekspor_data(self):
        if not self.data_mhs:
            messagebox.showwarning("Peringatan", "Tidak ada data untuk diekspor.")
            return
            
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", 
                                                 filetypes=[("Text Files", "*.txt")],
                                                 title="Simpan File Data Mahasiswa")
        if file_path:
            try:
                with open(file_path, "w") as file:
                    file.write("=== DATA MAHASISWA ===\n")
                    for mhs in self.data_mhs.values():
                        file.write(f"{mhs.info()}\n")
                messagebox.showinfo("Sukses", f"Data berhasil diekspor ke:\n{file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Gagal mengekspor data: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiManajemenMahasiswa(root)
    root.mainloop()