import tkinter as tk
from tkinter import ttk, messagebox

class UserListView(tk.Frame):
    def __init__(self, parent, user_controller):
        super().__init__(parent, bg="#f4f6f9")
        self.user_controller = user_controller
        self.setup_ui()

    def setup_ui(self):
        # 1. Header Atas
        header = tk.Frame(self, bg="#0284c7", height=60, padx=20, pady=12)
        header.pack(fill="x")

        lbl_judul = tk.Label(
            header, text="Data Petugas & Dokter (Manajemen User)",
            font=("Segoe UI", 13, "bold"), bg="#0284c7", fg="white"
        )
        lbl_judul.pack(side="left")

        # 2. Toolbar Tombol Aksi sesuai Wireframe (Kembali, Tambah, Detail, Edit, Hapus)
        toolbar = tk.Frame(self, bg="#f4f6f9", padx=20, pady=12)
        toolbar.pack(fill="x")

        btn_kembali = tk.Button(
            toolbar, text="← Kembali", font=("Segoe UI", 9, "bold"),
            bg="#64748b", fg="white", relief="flat", padx=12, pady=5, cursor="hand2",
            command=self.user_controller.kembali_ke_beranda
        )
        btn_kembali.pack(side="left", padx=(0, 8))

        btn_tambah = tk.Button(
            toolbar, text="+ Tambah", font=("Segoe UI", 9, "bold"),
            bg="#0285c7", fg="white", relief="flat", padx=12, pady=5, cursor="hand2",
            command=self.user_controller.tampilkan_form_tambah
        )
        btn_tambah.pack(side="left", padx=(0, 8))

        btn_detail = tk.Button(
            toolbar, text="Detail", font=("Segoe UI", 9, "bold"),
            bg="#0ea5e9", fg="white", relief="flat", padx=12, pady=5, cursor="hand2",
            command=self.aksi_detail
        )
        btn_detail.pack(side="left", padx=(0, 8))

        btn_edit = tk.Button(
            toolbar, text="Edit", font=("Segoe UI", 9, "bold"),
            bg="#f59e0b", fg="white", relief="flat", padx=12, pady=5, cursor="hand2",
            command=lambda: messagebox.showinfo("Info", "Fitur Edit User akan diimplementasikan pada Pertemuan 12.")
        )
        btn_edit.pack(side="left", padx=(0, 8))

        btn_hapus = tk.Button(
            toolbar, text="Hapus", font=("Segoe UI", 9, "bold"),
            bg="#ef4444", fg="white", relief="flat", padx=12, pady=5, cursor="hand2",
            command=lambda: messagebox.showinfo("Info", "Fitur Hapus User akan diimplementasikan pada Pertemuan 12.")
        )
        btn_hapus.pack(side="left")

        # 3. Container Tabel (ttk.Treeview + ttk.Scrollbar)
        table_frame = tk.Frame(self, bg="white", padx=20, pady=10)
        table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        # Konfigurasi Scrollbar Vertikal
        scrollbar_y = ttk.Scrollbar(table_frame, orient="vertical")
        scrollbar_y.pack(side="right", fill="y")

        # Definisi Kolom Treeview
        kolom = ("id", "username", "nama_lengkap", "role")
        self.tree = ttk.Treeview(
            table_frame, columns=kolom, show="headings",
            yscrollcommand=scrollbar_y.set, height=12
        )
        scrollbar_y.config(command=self.tree.yview)

        # Pengaturan Heading & Lebar Kolom
        self.tree.heading("id", text="ID")
        self.tree.heading("username", text="Username")
        self.tree.heading("nama_lengkap", text="Nama Lengkap")
        self.tree.heading("role", text="Role")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("username", width=150, anchor="w")
        self.tree.column("nama_lengkap", width=280, anchor="w")
        self.tree.column("role", width=120, anchor="center")

        self.tree.pack(fill="both", expand=True)

        # Event Binding: Klik ganda baris tabel untuk melihat detail user
        self.tree.bind("<Double-1>", lambda event: self.aksi_detail())

    def muat_data_tabel(self, daftar_user):
        """Menghapus isi tabel lama dan mengisi ulang dengan data terbaru."""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for user in daftar_user:
            self.tree.insert(
                "", "end",
                values=(user["id"], user["username"], user["nama_lengkap"], user["role"].capitalize())
            )

    def aksi_detail(self):
        """Mengambil data baris yang sedang dipilih pada Treeview."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih salah satu baris data user terlebih dahulu!")
            return
        values = self.tree.item(selected[0], "values")
        self.user_controller.tampilkan_detail_user(values)


class UserFormView(tk.Frame):
    def __init__(self, parent, user_controller):
        super().__init__(parent, bg="#f4f6f9")
        self.user_controller = user_controller
        self.setup_ui()

    def setup_ui(self):
        # 1. Header Atas
        header = tk.Frame(self, bg="#0284c7", height=60, padx=20, pady=12)
        header.pack(fill="x")

        lbl_judul = tk.Label(
            header, text="Input Data User Baru",
            font=("Segoe UI", 13, "bold"), bg="#0284c7", fg="white"
        )
        lbl_judul.pack(side="left")

        # 2. Card Form Tengah sesuai Wireframe
        card = tk.Frame(self, bg="white", padx=35, pady=25, relief="groove", bd=1)
        card.place(relx=0.5, rely=0.53, anchor="center", width=460)

        # Nama Lengkap
        tk.Label(card, text="Nama Lengkap", font=("Segoe UI", 10, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_nama = ttk.Entry(card, font=("Segoe UI", 10))
        self.entry_nama.pack(fill="x", pady=(4, 12), ipady=3)

        # Username
        tk.Label(card, text="Username", font=("Segoe UI", 10, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_username = ttk.Entry(card, font=("Segoe UI", 10))
        self.entry_username.pack(fill="x", pady=(4, 12), ipady=3)

        # Password
        tk.Label(card, text="Password", font=("Segoe UI", 10, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_password = ttk.Entry(card, font=("Segoe UI", 10), show="*")
        self.entry_password.pack(fill="x", pady=(4, 12), ipady=3)

        # Role (Menggunakan ttk.Combobox)
        tk.Label(card, text="Role", font=("Segoe UI", 10, "bold"), bg="white", anchor="w").pack(fill="x")
        self.combo_role = ttk.Combobox(
            card, font=("Segoe UI", 10),
            values=["petugas", "dokter"], state="readonly"
        )
        self.combo_role.pack(fill="x", pady=(4, 20), ipady=3)

        # Frame Tombol Bawah (Kembali & Tambah)
        btn_frame = tk.Frame(card, bg="white")
        btn_frame.pack(fill="x")

        btn_kembali = tk.Button(
            btn_frame, text="Kembali", font=("Segoe UI", 10, "bold"),
            bg="#64748b", fg="white", relief="flat", padx=18, pady=6, cursor="hand2",
            command=self.user_controller.tampilkan_daftar_user
        )
        btn_kembali.pack(side="left")

        btn_simpan = tk.Button(
            btn_frame, text="Tambah", font=("Segoe UI", 10, "bold"),
            bg="#0284c7", fg="white", relief="flat", padx=22, pady=6, cursor="hand2",
            command=self.aksi_simpan
        )
        btn_simpan.pack(side="right")

        # Event Binding: Tekan Enter pada Password untuk langsung menyimpan
        self.entry_password.bind("<Return>", lambda event: self.aksi_simpan())
        self.entry_nama.focus()

    def aksi_simpan(self):
        nama_lengkap = self.entry_nama.get().strip()
        username = self.entry_username.get().strip()
        password = self.entry_password.get().strip()
        role = self.combo_role.get().strip()

        self.user_controller.simpan_user_baru(nama_lengkap, username, password, role)