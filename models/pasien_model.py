import sqlite3
from models.database import Database

class PasienModel:
    def __init__(self):
        self.db = Database()

    def get_all_pasien(self):
        """Mengambil seluruh data pasien dari tabel pasien (Read)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = """
            SELECT id, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon
            FROM pasien
            ORDER BY id DESC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def create_pasien(self, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon):
        """Menyimpan data pendaftaran pasien baru ke tabel pasien (Create)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO pasien (nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon)
                VALUES (?, ?, ?, ?, ?, ?)
            """
            cursor.execute(query, (nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon))
            conn.commit()
            return True, "Data pasien berhasil didaftarkan."
        except sqlite3.IntegrityError:
            return False, f"Nomor RM '{nomor_rm}' sudah terdaftar! Gunakan Nomor RM yang unik."
        finally:
            conn.close()

    def update_pasien(self, pasien_id, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon):
        """Memperbarui data pasien yang sudah ada berdasarkan ID (Update)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                UPDATE pasien
                SET nomor_rm = ?, nama = ?, tanggal_lahir = ?,
                    jenis_kelamin = ?, alamat = ?, no_telepon = ?
                WHERE id = ?
            """
            cursor.execute(
                query,
                (nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon, pasien_id)
            )
            conn.commit()
            return True, "Data pasien berhasil diperbarui."
        except sqlite3.IntegrityError:
            return False, f"Nomor RM '{nomor_rm}' sudah digunakan oleh pasien lain!"
        finally:
            conn.close()

    def delete_pasien(self, pasien_id):
        """Menghapus data pasien berdasarkan ID (Delete)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM pasien WHERE id = ?"
            cursor.execute(query, (pasien_id,))
            conn.commit()
            return True, "Data pasien berhasil dihapus."
        except sqlite3.Error as e:
            return False, f"Gagal menghapus data pasien: {e}"
        finally:
            conn.close()

    def search_pasien(self, keyword):
        """Mencari data pasien secara dinamis berdasarkan Nomor RM atau Nama (SQL LIKE)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        pola = f"%{keyword}%"
        query = """
            SELECT id, nomor_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon
            FROM pasien
            WHERE nomor_rm LIKE ? OR nama LIKE ?
            ORDER BY id DESC
        """
        cursor.execute(query, (pola, pola))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]