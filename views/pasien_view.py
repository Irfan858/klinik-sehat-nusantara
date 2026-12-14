import tkinter as tk
from tkinter import ttk, messagebox

class PasienView(tk.Frame):
    def __init__(self, parent, pasien_controller):
        super().__init__(parent, bg="#f4f6f9")
        self.pasien_controller = pasien_controller
        self.selected_pasien_id = None
        self.setup_ui()

    def setup_ui(self):
        # 1. Header Atas
        header = tk.Frame(self, bg="#0284c7", height=55, padx=20, pady=10)
        header.pack(fill="x")

        lbl_judul = tk.Label(
            header, text="Manajemen Data Pasien",
            font=("Segoe UI", 13, "bold"), bg="#0284c7", fg="white"
        )
        lbl_judul.pack(side="left")

        btn_kembali = tk.Button(
            header, text="← Kembali ke Menu Utama", font=("Segoe UI", 9, "bold"),
            bg="#475569", fg="white", relief="flat", padx=12, pady=4, cursor="hand2",
            command=self.pasien_controller.kembali_ke_beranda
        )
        btn_kembali.pack(side="right")

        # 2. Container Utama (Split Kiri: Form, Kanan: Search + Tabel)
        main_container = tk.Frame(self, bg="#f4f6f9", padx=15, pady=15)
        main_container.pack(fill="both", expand=True)

        # ================= PANEL KIRI: FORM PASIEN =================
        form_frame = tk.LabelFrame(
            main_container, text=" Form Data Pasien ",
            font=("Segoe UI", 10, "bold"), bg="white", fg="#1e293b",
            padx=15, pady=10
        )
        form_frame.pack(side="left", fill="y", padx=(0, 12))

        self.lbl_mode = tk.Label(
            form_frame, text="Mode: Tambah Pasien Baru",
            font=("Segoe UI", 8, "bold"), bg="#e0f2fe", fg="#0369a1", pady=4
        )
        self.lbl_mode.pack(fill="x", pady=(0, 8))

        tk.Label(form_frame, text="Nomor RM (misal: RM-003)", font=("Segoe UI", 9, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_no_rm = ttk.Entry(form_frame, font=("Segoe UI", 9), width=32)
        self.entry_no_rm.pack(fill="x", pady=(2, 7), ipady=2)

        tk.Label(form_frame, text="Nama Pasien", font=("Segoe UI", 9, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_nama = ttk.Entry(form_frame, font=("Segoe UI", 9))
        self.entry_nama.pack(fill="x", pady=(2, 7), ipady=2)

        tk.Label(form_frame, text="Tanggal Lahir (YYYY-MM-DD)", font=("Segoe UI", 9, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_tgl_lahir = ttk.Entry(form_frame, font=("Segoe UI", 9))
        self.entry_tgl_lahir.pack(fill="x", pady=(2, 7), ipady=2)

        tk.Label(form_frame, text="Jenis Kelamin", font=("Segoe UI", 9, "bold"), bg="white", anchor="w").pack(fill="x")
        jk_frame = tk.Frame(form_frame, bg="white")
        jk_frame.pack(fill="x", pady=(2, 7))

        self.var_jk = tk.StringVar(value="L")
        ttk.Radiobutton(jk_frame, text="Laki-Laki (L)", variable=self.var_jk, value="L").pack(side="left", padx=(0, 15))
        ttk.Radiobutton(jk_frame, text="Perempuan (P)", variable=self.var_jk, value="P").pack(side="left")

        tk.Label(form_frame, text="Nomor Telepon", font=("Segoe UI", 9, "bold"), bg="white", anchor="w").pack(fill="x")
        self.entry_telp = ttk.Entry(form_frame, font=("Segoe UI", 9))
        self.entry_telp.pack(fill="x", pady=(2, 7), ipady=2)

        tk.Label(form_frame, text="Alamat", font=("Segoe UI", 9, "bold"), bg="white", anchor="w").pack(fill="x")
        self.text_alamat = tk.Text(form_frame, font=("Segoe UI", 9), height=3, width=30, relief="solid", bd=1)
        self.text_alamat.pack(fill="x", pady=(2, 10))

        # Baris Tombol 1: Tambah & Update
        btn_row1 = tk.Frame(form_frame, bg="white")
        btn_row1.pack(fill="x", pady=(2, 5))

        self.btn_simpan = tk.Button(
            btn_row1, text="+ Tambah", font=("Segoe UI", 9, "bold"),
            bg="#0284c7", fg="white", relief="flat", pady=6, cursor="hand2",
            command=self.aksi_simpan
        )
        self.btn_simpan.pack(side="left", fill="x", expand=True, padx=(0, 4))

        self.btn_update = tk.Button(
            btn_row1, text="Update", font=("Segoe UI", 9, "bold"),
            bg="#cbd5e1", fg="white", relief="flat", pady=6, state="disabled",
            command=self.aksi_update
        )
        self.btn_update.pack(side="right", fill="x", expand=True, padx=(4, 0))

        # Baris Tombol 2: Hapus & Reset
        btn_row2 = tk.Frame(form_frame, bg="white")
        btn_row2.pack(fill="x")

        self.btn_hapus = tk.Button(
            btn_row2, text="Hapus", font=("Segoe UI", 9, "bold"),
            bg="#cbd5e1", fg="white", relief="flat", pady=6, state="disabled",
            command=self.aksi_hapus
        )
        self.btn_hapus.pack(side="left", fill="x", expand=True, padx=(0, 4))

        self.btn_reset = tk.Button(
            btn_row2, text="Reset Form", font=("Segoe UI", 9, "bold"),
            bg="#64748b", fg="white", relief="flat", pady=6, cursor="hand2",
            command=self.reset_form
        )
        self.btn_reset.pack(side="right", fill="x", expand=True, padx=(4, 0))

        # ================= PANEL KANAN: SEARCH & TABEL =================
        right_frame = tk.Frame(main_container, bg="#f4f6f9")
        right_frame.pack(side="right", fill="both", expand=True)

        search_frame = tk.Frame(right_frame, bg="white", padx=12, pady=10, relief="groove", bd=1)
        search_frame.pack(fill="x", pady=(0, 10))

        tk.Label(search_frame, text="Cari Pasien (No. RM / Nama):", font=("Segoe UI", 9, "bold"), bg="white").pack(side="left", padx=(0, 8))
        self.entry_cari = ttk.Entry(search_frame, font=("Segoe UI", 9))
        self.entry_cari.pack(side="left", fill="x", expand=True, padx=(0, 8), ipady=2)

        self.entry_cari.bind("<KeyRelease>", self.aksi_cari)

        btn_cari = tk.Button(
            search_frame, text="Cari", font=("Segoe UI", 9, "bold"),
            bg="#0ea5e9", fg="white", relief="flat", padx=12, pady=3, cursor="hand2",
            command=self.aksi_cari
        )
        btn_cari.pack(side="left")

        action_bar = tk.Frame(right_frame, bg="#f4f6f9")
        action_bar.pack(fill="x", pady=(0, 8))

        tk.Label(
            action_bar, text="Tips: Klik salah satu baris tabel untuk mengedit atau menghapus data pasien.",
            font=("Segoe UI", 8, "italic"), bg="#f4f6f9", fg="#64748b"
        ).pack(side="left")

        tk.Button(
            action_bar, text="Lihat Riwayat Medis", font=("Segoe UI", 9, "bold"),
            bg="#10b981", fg="white", relief="flat", padx=10, pady=4, cursor="hand2",
            command=lambda: messagebox.showinfo("Info", "Fitur Riwayat Medis (Show MR) akan diimplementasikan pada Pertemuan 13.")
        ).pack(side="right")

        table_frame = tk.Frame(right_frame, bg="white", padx=10, pady=10, relief="groove", bd=1)
        table_frame.pack(fill="both", expand=True)

        scroll_y = ttk.Scrollbar(table_frame, orient="vertical")
        scroll_y.pack(side="right", fill="y")

        scroll_x = ttk.Scrollbar(table_frame, orient="horizontal")
        scroll_x.pack(side="bottom", fill="x")

        kolom = ("id", "nomor_rm", "nama", "tanggal_lahir", "jenis_kelamin", "no_telepon", "alamat")
        self.tree = ttk.Treeview(
            table_frame, columns=kolom, show="headings",
            yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set
        )
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)

        self.tree.heading("id", text="ID")
        self.tree.heading("nomor_rm", text="Nomor RM")
        self.tree.heading("nama", text="Nama Pasien")
        self.tree.heading("tanggal_lahir", text="Tgl Lahir")
        self.tree.heading("jenis_kelamin", text="JK")
        self.tree.heading("no_telepon", text="No. Telepon")
        self.tree.heading("alamat", text="Alamat")

        self.tree.column("id", width=40, anchor="center")
        self.tree.column("nomor_rm", width=85, anchor="center")
        self.tree.column("nama", width=150, anchor="w")
        self.tree.column("tanggal_lahir", width=90, anchor="center")
        self.tree.column("jenis_kelamin", width=40, anchor="center")
        self.tree.column("no_telepon", width=110, anchor="w")
        self.tree.column("alamat", width=180, anchor="w")

        self.tree.pack(fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.aksi_pilih_baris)

    def muat_data_tabel(self, daftar_pasien):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for p in daftar_pasien:
            self.tree.insert(
                "", "end",
                values=(
                    p["id"], p["nomor_rm"], p["nama"], p["tanggal_lahir"],
                    p["jenis_kelamin"], p["no_telepon"], p["alamat"]
                )
            )

    def ambil_input_form(self):
        return (
            self.entry_no_rm.get().strip(),
            self.entry_nama.get().strip(),
            self.entry_tgl_lahir.get().strip(),
            self.var_jk.get(),
            self.text_alamat.get("1.0", "end").strip(),
            self.entry_telp.get().strip()
        )

    def aksi_simpan(self):
        nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon = self.ambil_input_form()
        self.pasien_controller.simpan_pasien_baru(
            nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon
        )

    def aksi_update(self):
        if self.selected_pasien_id is None:
            return
        nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon = self.ambil_input_form()
        self.pasien_controller.perbarui_pasien(
            self.selected_pasien_id, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon
        )

    def aksi_hapus(self):
        if self.selected_pasien_id is None:
            return
        nama_pasien = self.entry_nama.get().strip()
        self.pasien_controller.hapus_pasien(self.selected_pasien_id, nama_pasien)

    def aksi_cari(self, event=None):
        keyword = self.entry_cari.get().strip()
        self.pasien_controller.cari_pasien(keyword)

    def aksi_pilih_baris(self, event=None):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.isi_form(values)
        self.atur_mode_edit(True)

    def isi_form(self, values):
        pasien_id, nomor_rm, nama, tgl_lahir, jk, no_telp, alamat = values
        self.selected_pasien_id = int(pasien_id)

        self.entry_no_rm.delete(0, "end")
        self.entry_no_rm.insert(0, nomor_rm)

        self.entry_nama.delete(0, "end")
        self.entry_nama.insert(0, nama)

        self.entry_tgl_lahir.delete(0, "end")
        self.entry_tgl_lahir.insert(0, tgl_lahir)

        self.var_jk.set(jk)

        self.entry_telp.delete(0, "end")
        self.entry_telp.insert(0, no_telp)

        self.text_alamat.delete("1.0", "end")
        self.text_alamat.insert("1.0", alamat)

    def atur_mode_edit(self, is_edit):
        if is_edit:
            self.lbl_mode.config(
                text=f"Mode: Edit Data Pasien (ID: {self.selected_pasien_id})",
                bg="#fef3c7", fg="#b45309"
            )
            self.btn_simpan.config(state="disabled", bg="#cbd5e1", cursor="arrow")
            self.btn_update.config(state="normal", bg="#f59e0b", cursor="hand2")
            self.btn_hapus.config(state="normal", bg="#ef4444", cursor="hand2")
        else:
            self.lbl_mode.config(
                text="Mode: Tambah Pasien Baru",
                bg="#e0f2fe", fg="#0369a1"
            )
            self.btn_simpan.config(state="normal", bg="#0284c7", cursor="hand2")
            self.btn_update.config(state="disabled", bg="#cbd5e1", cursor="arrow")
            self.btn_hapus.config(state="disabled", bg="#cbd5e1", cursor="arrow")

    def reset_form(self):
        self.selected_pasien_id = None
        self.entry_no_rm.delete(0, "end")
        self.entry_nama.delete(0, "end")
        self.entry_tgl_lahir.delete(0, "end")
        self.var_jk.set("L")
        self.entry_telp.delete(0, "end")
        self.text_alamat.delete("1.0", "end")

        for item in self.tree.selection():
            self.tree.selection_remove(item)

        self.atur_mode_edit(False)
        self.entry_no_rm.focus()