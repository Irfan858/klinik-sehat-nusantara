from tkinter import messagebox
from models.pasien_model import PasienModel
from views.pasien_view import PasienView

class PasienController:
    def __init__(self, auth_controller):
        self.auth_controller = auth_controller
        self.root = auth_controller.root
        self.pasien_model = PasienModel()
        self.view = None

    def kembali_ke_beranda(self):
        self.auth_controller.tampilkan_beranda()

    def tampilkan_halaman_pasien(self):
        self.view = PasienView(self.root, self)
        self.muat_ulang_tabel()
        self.auth_controller.ganti_frame(self.view)

    def muat_ulang_tabel(self):
        daftar_pasien = self.pasien_model.get_all_pasien()
        self.view.muat_data_tabel(daftar_pasien)

    def simpan_pasien_baru(self, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon):
        if not nomor_rm or not nama or not tanggal_lahir:
            messagebox.showwarning(
                "Validasi Input",
                "Nomor RM, Nama Pasien, dan Tanggal Lahir wajib diisi!"
            )
            return

        sukses, pesan = self.pasien_model.create_pasien(
            nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon
        )
        if sukses:
            messagebox.showinfo("Berhasil", pesan)
            self.view.reset_form()
            self.muat_ulang_tabel()
        else:
            messagebox.showerror("Gagal Menyimpan", pesan)

    def perbarui_pasien(self, pasien_id, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon):
        if not nomor_rm or not nama or not tanggal_lahir:
            messagebox.showwarning(
                "Validasi Input",
                "Nomor RM, Nama Pasien, dan Tanggal Lahir tidak boleh kosong!"
            )
            return

        sukses, pesan = self.pasien_model.update_pasien(
            pasien_id, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon
        )
        if sukses:
            messagebox.showinfo("Berhasil", pesan)
            self.view.reset_form()
            self.muat_ulang_tabel()
        else:
            messagebox.showerror("Gagal Memperbarui", pesan)

    def hapus_pasien(self, pasien_id, nama_pasien):
        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus Data",
            f"Apakah Anda yakin ingin menghapus data pasien '{nama_pasien}'?\n\n"
            "Perhatian: Seluruh riwayat rekam medis milik pasien ini juga akan terhapus."
        )
        if not konfirmasi:
            return

        sukses, pesan = self.pasien_model.delete_pasien(pasien_id)
        if sukses:
            messagebox.showinfo("Berhasil", pesan)
            self.view.reset_form()
            self.muat_ulang_tabel()
        else:
            messagebox.showerror("Gagal Menghapus", pesan)

    def cari_pasien(self, keyword):
        if not keyword:
            self.muat_ulang_tabel()
        else:
            hasil = self.pasien_model.search_pasien(keyword)
            self.view.muat_data_tabel(hasil)