from tkinter import messagebox
from models.user_model import UserModel
from views.login_view import LoginView
from views.dashboard_view import DashboardView
from controllers.user_controller import UserController

class AuthController:
    def __init__(self, root):
        self.root = root
        self.user_model = UserModel()
        self.current_user = None
        self.current_frame = None

    def ganti_frame(self, frame_baru):
        """Menghapus frame lama dan menampilkan frame baru di jendela utama."""
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame_baru
        self.current_frame.pack(fill="both", expand=True)

    def tampilkan_login(self):
        """Menampilkan Halaman Login."""
        self.current_user = None
        login_frame = LoginView(self.root, self)
        self.ganti_frame(login_frame)

    def tampilkan_beranda(self):
        """Menampilkan Halaman Menu Utama (Beranda) sesuai user yang login."""
        dashboard_frame = DashboardView(self.root, self, self.current_user)
        self.ganti_frame(dashboard_frame)

    def buka_manajemen_user(self):
        """Membuka modul Manajemen Petugas & Dokter (Fitur 3)."""
        user_controller = UserController(self)
        user_controller.tampilkan_daftar_user()

    def proses_login(self, username, password):
        """Validasi input dan autentikasi ke database SQLite."""
        if not username or not password:
            messagebox.showwarning("Validasi Input", "Username dan Password tidak boleh kosong!")
            return

        user = self.user_model.cek_login(username, password)
        if user:
            self.current_user = user
            messagebox.showinfo(
                "Login Berhasil",
                f"Selamat datang, {user['nama_lengkap']} ({user['role'].capitalize()})!"
            )
            self.tampilkan_beranda()
        else:
            messagebox.showerror(
                "Login Gagal",
                "Username atau Password salah! Silahkan periksa kembali akun Anda."
            )

    def proses_logout(self):
        """Konfirmasi logout sesuai Activity Diagram Logout."""
        konfirmasi = messagebox.askyesno(
            "Konfirmasi Logout",
            "Apakah Anda yakin ingin keluar dari sistem?"
        )
        if konfirmasi:
            self.tampilkan_login()