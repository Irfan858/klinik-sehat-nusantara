import tkinter as tk
from tkinter import ttk

class LoginView(tk.Frame):
    def __init__(self, parent, auth_controller):
        super().__init__(parent, bg="#f4f6f9")
        self.auth_controller = auth_controller
        self.setup_ui()
    
    def setup_ui(self):
        # Container Tengah (Card Login)
        card = tk.Frame(self, bg="white", padx=40, pady=35, relief="groove", bd=1)
        card.place(relx=0.5, rely=0.5, anchor="center")
        
        # Label 1 Header
        lbl_judul1 = tk.Label(
            card, text='"Selamat Datang Di Aplikasi Rekam Medis"',
            font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b"
        )
        lbl_judul1.pack(pady=(0, 8))
        
        # Label 2 Header
        lbl_judul2 = tk.Label(
            card, text='"Klinik Sehat Nusantara"',
            font=("Segoe UI", 13, "bold"), bg="white", fg="#0284c7"
        )
        lbl_judul2.pack(pady=(0, 8))
        
        # Sub Header
        lbl_sub = tk.Label(
            card, text="Silahkan Login dengan menggunakan akun yang telah terdaftar dalam sistem",
            font=("Segoe UI", 9), bg="white", fg="#64748b", wraplength=320, justify="center"
        )
        lbl_sub.pack(pady=(0, 20))
        
        # Form Input
        # Input Username
        tk.Label(card, text="Username", font=("Segoe UI", 10, "bold"), bg="white", anchor='w').pack(fill="x")
        self.entry_username = ttk.Entry(card, font=("Segoe UI", 10, "bold"), width=35)
        self.entry_username.pack(fill="x", pady=(4, 12), ipady=4)
        
        # Input Password
        tk.Label(card, text="Password", font=("Segoe UI", 10, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_password = ttk.Entry(card, font=("Segoe UI", 10), width=35, show="*")
        self.entry_password.pack(fill="x", pady=(4, 20), ipady=4)
        
        # Tombol Login
        btn_login = tk.Button(
            card, text="Login", font=("Segoe UI", 10, "bold"), bg="#0284c7", fg="white", activebackground="#0369a1", activeforeground="white",
            cursor="hand2", relief="flat", pady=7, command=self.aksi_login
        )
        btn_login.pack(fill="x")
        
        # Bind Tombol Enter agar langsung memicu login
        self.entry_password.bind("<Return>", lambda event: self.aksi_login())
        self.entry_username.focus()
    
    def aksi_login(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get().strip()
        self.auth_controller.proses_login(username, password)