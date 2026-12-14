import sqlite3
from models.database import Database

class UserModel:
    def __init__(self):
        self.db = Database()

    def cek_login(self, username, password):
        """Memeriksa kredensial user di tabel users."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = """
            SELECT id, username, nama_lengkap, role 
            FROM users 
            WHERE username = ? AND password = ?
        """
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            return dict(user)
        return None

    def get_all_users(self):
        """Mengambil seluruh data petugas dan dokter dari tabel users (Read)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = "SELECT id, username, nama_lengkap, role FROM users ORDER BY id ASC"
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def get_user_by_id(self, user_id):
        """Mengambil satu data user berdasarkan ID untuk kebutuhan Edit."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = "SELECT id, username, nama_lengkap, role FROM users WHERE id = ?"
        cursor.execute(query, (user_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

    def create_user(self, username, password, nama_lengkap, role):
        """Menambahkan akun petugas atau dokter baru ke tabel users (Create)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO users (username, password, nama_lengkap, role)
                VALUES (?, ?, ?, ?)
            """
            cursor.execute(query, (username, password, nama_lengkap, role))
            conn.commit()
            return True, "Data user berhasil ditambahkan."
        except sqlite3.IntegrityError:
            return False, f"Username '{username}' sudah digunakan! Silahkan pilih username lain."
        finally:
            conn.close()

    def update_user(self, user_id, username, nama_lengkap, role, password=None):
        """Memperbarui data user berdasarkan ID (Update)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            if password:
                query = """
                    UPDATE users
                    SET username = ?, password = ?, nama_lengkap = ?, role = ?
                    WHERE id = ?
                """
                cursor.execute(query, (username, password, nama_lengkap, role, user_id))
            else:
                query = """
                    UPDATE users
                    SET username = ?, nama_lengkap = ?, role = ?
                    WHERE id = ?
                """
                cursor.execute(query, (username, nama_lengkap, role, user_id))
            conn.commit()
            return True, "Data user berhasil diperbarui."
        except sqlite3.IntegrityError:
            return False, f"Username '{username}' sudah digunakan oleh akun lain!"
        finally:
            conn.close()

    def delete_user(self, user_id):
        """Menghapus akun user berdasarkan ID (Delete)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM users WHERE id = ?"
            cursor.execute(query, (user_id,))
            conn.commit()
            return True, "Data user berhasil dihapus."
        except sqlite3.IntegrityError:
            return False, (
                "User tidak dapat dihapus karena masih tercatat sebagai dokter pemeriksa "
                "pada data rekam medis (ON DELETE RESTRICT)!"
            )
        finally:
            conn.close()