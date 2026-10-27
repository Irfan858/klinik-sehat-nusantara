from models.database import Database

class UserModel:
    def __init__(self):
        self.db = Database()
    
    def cek_login(self, username, password):
        # Memeriksa Kredensial User di tabel users
        conn = self.db.get_connection()
        cursor = conn.cursor()
        query = """
            SELECT id, username, nama_lengkap, role FROM users
            WHERE username = ? AND password = ?
        """
        
        cursor.execute(query, (username, password))
        user = cursor.fetchone()
        conn.close()
        
        # Mengembalikan Data user dalam bentuk dictionary jika ditemukan
        if user:
            return dict(user)
        return None
        