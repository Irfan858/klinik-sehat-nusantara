from tkinter import messagebox
from models.user_model import UserModel
from views.user_view import UserListView, UserFormView

class UserController:
    def __init__(self, auth_controller):
        self.auth_controller = auth_controller
        self.root = auth_controller.root
        self.user_model = UserModel()

    def kembali_ke_beranda(self):
        """Navigasi kembali ke Halaman Menu Utama."""
        self.auth_controller.tampilkan_beranda()

    def tampilkan_daftar_user(self):
        """Menampilkan halaman Data Petugas & Dokter beserta isi tabelnya."""
        view = UserListView(self.root, self)
        daftar_user = self.user_model.get_all_users()
        view.muat_data_tabel(daftar_user)
        self.auth_controller.ganti_frame(view)

    def tampilkan_form_tambah(self):
        """Menampilkan halaman Form Input Data User Baru."""
        form_view = UserFormView(self.root, self)
        self.auth_controller.ganti_frame(form_view)

    def simpan_user_baru(self, nama_lengkap, username, password, role):
        """Validasi form input dan menyimpan user baru ke database SQLite."""
        # 1. Validasi form kosong
        if not nama_lengkap or not username or not password or not role:
            messagebox.showwarning(
                "Validasi Input",
                "Semua kolom (Nama Lengkap, Username, Password, dan Role) wajib diisi!"
            )
            return

        # 2. Validasi panjang password minimal
        if len(password) < 6:
            messagebox.showwarning(
                "Validasi Password",
                "Password minimal harus terdiri dari 6 karakter!"
            )
            return

        # 3. Simpan ke database melalui UserModel
        sukses, pesan = self.user_model.create_user(username, password, nama_lengkap, role)
        if sukses:
            messagebox.showinfo("Berhasil", pesan)
            # Kembali ke halaman daftar user dan muat ulang data terbaru
            self.tampilkan_daftar_user()
        else:
            messagebox.showerror("Gagal Menyimpan", pesan)

    def tampilkan_detail_user(self, values):
        """Menampilkan ringkasan detail user yang dipilih dari Treeview."""
        user_id, username, nama_lengkap, role = values
        info = (
            f"ID User      : {user_id}\n"
            f"Nama Lengkap : {nama_lengkap}\n"
            f"Username     : {username}\n"
            f"Role Akses   : {role}"
        )
        messagebox.showinfo("Detail Data User", info)