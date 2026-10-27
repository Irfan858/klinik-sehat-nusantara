import tkinter as tk
from tkinter import messagebox

class DashboardView(tk.Frame):
    def __init__(self, parent, auth_controller, user_data):
        super().__init__(parent, bg="#f4f6f9")
        self.auth_controller = auth_controller
        self.user_data = user_data # Dictionary Berisi id, username, nama_lengkap, role
        self.setup_ui()
    
    def setup_ui(self):
        # 1. Header Atas
        header = tk.Frame(self, bg="#0284c7", height=60, padx=20,pady=12)
        header.pack(fill="x")
        
        lbl_app = tk.Label(
            header, text='Aplikasi Rekam Medis "Klinik Sehat Nusantara"', font=("Segoe UI", 13, "bold"), bg="#0284c7", fg="white"
        )
        lbl_app.pack(side="left")
        
        # Button Logout
        btn_logout = tk.Button(
            header, text="Logout", font=("Segoe UI", 9, "bold"), bg="#ef4444", fg="white", activebackground="#dc2626", activeforeground="white",
            relief="flat", padx=14, pady=4, cursor="hand2", command=self.auth_controller.proses_logout
        )
        btn_logout.pack(side="right")
        
        # 2. Area Konten Tengah (Menu Utama)
        content = tk.Frame(self, bg="white", padx=40, pady=30, relief="groove", bd=1)
        content.place(relx=0.5, rely=0.5, anchor="center", width=550, height=340)
        
        lbl_menu = tk.Label(
            content, text="Menu Utama", font=("Segoe UI", 16, "bold"), bg="white", fg="#1e293b"
        )
        lbl_menu.pack(pady=(0, 6))
        
        # Informasi Sapaan Nama Dan Role Sesuai Wireframe
        teks_sapaan = (
            f"Selamat datang kembali : {self.user_data['nama_lengkap']}, "
            f"Anda Sebagai : {self.user_data["role"].capitalize()}"
        )
        lbl_sapaan = tk.Label(
            content, text=teks_sapaan, font=("Segoe UI", 10, "italic"), bg="white", fg="#475569"
        )
        lbl_sapaan.pack(pady=(0, 25))
        
        # 3. Tombol Navigasi Menu Berdasarkan Roel
        role = self.user_data["role"]
        
        # Tombol 1 : Manajemen Data Pasien (Aktif untuk Petugas dan Dokter)
        self.btn_pasien = tk.Button(
            content, text="Manajemen Data Pasien", font=("Segoe UI", 10, "bold"),
            bg="#0ea5e9", fg="white", relief="flat", pady=8, cursor="hand2",
            command= lambda: self.info_modul("Manajemen Data Pasien (Pertemuan 11)")
        )
        self.btn_pasien.pack(fill="x", pady=5)
        
        # Tombol 2 : Manajemen Data User (Khusus Petugas)
        state_user = "normal" if role == "petugas" else "disabled"
        bg_user = "#0ea5e9" if role == "petugas" else "#cbd5e1"
        self.btn_pasien = tk.Button(
            content, text="Manajemen Data User", font=("Segoe UI", 10, "bold"),
            bg=bg_user, fg="white", relief="flat", pady=8, state=state_user, cursor="hand2",
            command= lambda: self.info_modul("Manajemen Data User (Pertemuan 10)")
        )
        self.btn_pasien.pack(fill="x", pady=5)
        
        # Tombol 3 : Input Data Rekam Medis (Khusus Dokter)
        state_rm = "normal" if role == "dokter" else "disabled"
        bg_rm = "#0ea5e9" if role == "dokter" else "#cbd5e1"
        self.btn_pasien = tk.Button(
            content, text="Input Data Rekam Medis", font=("Segoe UI", 10, "bold"),
            bg=bg_rm, fg="white", relief="flat", pady=8, state=state_rm, cursor="hand2",
            command= lambda: self.info_modul("Input Data Rekam Medis (Pertemuan 12)")
        )
        self.btn_pasien.pack(fill="x", pady=5)
        
        # 4. Footer Bawah Sesuai Wireframe
        footer = tk.Frame(self, bg="#e2e8f0", pady=8)
        footer.pack(side="bottom", fill="x")
        lbl_footer = tk.Label(
            footer, text="Dibuat Oleh : Informatika Medis TK 2 Akt 25",
            font=("Segoe UI", 9), bg="#e2e8f0", fg="#475569"
        )
        lbl_footer.pack()
        
    def info_modul(self, nama_fitur):
        messagebox.showinfo("Informasi Navigasi", f"Modul {nama_fitur} akan Dihubungkan pada Pertemuan Berikutnya")