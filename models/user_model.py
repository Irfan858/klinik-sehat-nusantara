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