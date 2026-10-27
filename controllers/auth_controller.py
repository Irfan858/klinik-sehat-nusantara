from tkinter import messagebox
from models.user_model import UserModel
from views.login_view import LoginView
from views.dashboard_view import DashboardView

class AuthController:
    def __init__(self, root):
        self.root = root
        self.user_model = UserModel()
        self.current_user = None
        self.current_frame = None
    
    def ganti_frame(self, frame_baru):
        """Menghapus Frame Lama Dan menampilkan Frame Baru Di Jendela Utama"""
        if self.current_frame is not None:
            self.current_frame.destroy()
        self.current_frame = frame_baru
        self.current_frame.pack(fill="both", expand=True)
    
    def tampilkan_login(self):
        """Menampilkan Halaman Login"""
        self.current_user = None
        login_frame = LoginView(self.root, self)
        self.ganti_frame(login_frame)
    
    def tampilkan_beranda(self):
        """Menampilkan Halaman menu Utama (Beranda Sesuai dengan user yang login)"""
        dashboard_frame = DashboardView(self.root, self, self.current_user)
        self.ganti_frame(dashboard_frame)
    
    def proses_login(self, username, password):
        """Validasi Input dan autentikasi ke database SQLite"""
        if not username or not password:
            messagebox.showwarning("Validasi Input", "Username Dan Password tidak boleh kosong !")
            return
        
        user = self.user_model.cek_login(username, password)
        if user:
            self.current_user = user
            messagebox.showinfo(
                "Login Berhasil",
                f"Selamat Datang, {user['nama_lengkap']} ({user['role'].capitalize()}) !"
            )
            self.tampilkan_beranda()
        else:
            messagebox.showerror(
                "Login gagal",
                "Username atau password salah!, Silahkan Periksa kembali akun anda"
            )
    
    def proses_logout(self):
        """Konfirmasi Logout Sesuai Activity Diagram logout"""
        konfirmasi = messagebox.askyesno(
            "Konfirmasi Logout",
            "Apakah Anda Yakin Ingin Keluar Dari Sistem"
        )
        if konfirmasi:
            self.tampilkan_login()