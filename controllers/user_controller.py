from tkinter import messagebox
from models.user_model import UserModel
from views.user_view import UserListView, UserFormView

class UserController:
    def __init__(self, auth_controller):
        self.auth_controller = auth_controller
        self.root = auth_controller.root
        self.user_model = UserModel()

    def kembali_ke_beranda(self):
        self.auth_controller.tampilkan_beranda()

    def tampilkan_daftar_user(self):
        view = UserListView(self.root, self)
        daftar_user = self.user_model.get_all_users()
        view.muat_data_tabel(daftar_user)
        self.auth_controller.ganti_frame(view)

    def tampilkan_form_tambah(self):
        form_view = UserFormView(self.root, self)
        self.auth_controller.ganti_frame(form_view)

    def tampilkan_form_edit(self, user_id):
        user_data = self.user_model.get_user_by_id(user_id)
        if not user_data:
            messagebox.showerror("Error", "Data user tidak ditemukan!")
            return
        form_view = UserFormView(self.root, self, user_data=user_data)
        self.auth_controller.ganti_frame(form_view)

    def simpan_user_baru(self, nama_lengkap, username, password, role):
        if not nama_lengkap or not username or not password or not role:
            messagebox.showwarning(
                "Validasi Input",
                "Semua kolom (Nama Lengkap, Username, Password, dan Role) wajib diisi!"
            )
            return

        if len(password) < 6:
            messagebox.showwarning(
                "Validasi Password",
                "Password minimal harus terdiri dari 6 karakter!"
            )
            return

        sukses, pesan = self.user_model.create_user(username, password, nama_lengkap, role)
        if sukses:
            messagebox.showinfo("Berhasil", pesan)
            self.tampilkan_daftar_user()
        else:
            messagebox.showerror("Gagal Menyimpan", pesan)

    def perbarui_user(self, user_id, nama_lengkap, username, password, role):
        if not nama_lengkap or not username or not role:
            messagebox.showwarning(
                "Validasi Input",
                "Nama Lengkap, Username, dan Role tidak boleh kosong!"
            )
            return

        if password and len(password) < 6:
            messagebox.showwarning(
                "Validasi Password",
                "Jika ingin mengganti password, minimal harus terdiri dari 6 karakter!"
            )
            return

        sukses, pesan = self.user_model.update_user(
            user_id, username, nama_lengkap, role, password if password else None
        )
        if sukses:
            if self.auth_controller.current_user["id"] == user_id:
                self.auth_controller.current_user["nama_lengkap"] = nama_lengkap
                self.auth_controller.current_user["username"] = username
                self.auth_controller.current_user["role"] = role

            messagebox.showinfo("Berhasil", pesan)
            self.tampilkan_daftar_user()
        else:
            messagebox.showerror("Gagal Memperbarui", pesan)

    def hapus_user(self, user_id, nama_lengkap):
        if self.auth_controller.current_user["id"] == user_id:
            messagebox.showwarning(
                "Aksi Ditolak",
                "Anda tidak dapat menghapus akun yang sedang digunakan untuk login!"
            )
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus User",
            f"Apakah Anda yakin ingin menghapus akun '{nama_lengkap}'?"
        )
        if not konfirmasi:
            return

        sukses, pesan = self.user_model.delete_user(user_id)
        if sukses:
            messagebox.showinfo("Berhasil", pesan)
            self.tampilkan_daftar_user()
        else:
            messagebox.showerror("Gagal Menghapus", pesan)

    def tampilkan_detail_user(self, values):
        user_id, username, nama_lengkap, role = values
        info = (
            f"ID User      : {user_id}\n"
            f"Nama Lengkap : {nama_lengkap}\n"
            f"Username     : {username}\n"
            f"Role Akses   : {role}"
        )
        messagebox.showinfo("Detail Data User", info)