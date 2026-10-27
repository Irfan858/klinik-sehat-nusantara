import sqlite3
import os

class Database :
    def __init__(self, db_path="database/db-klinik-nusantara.sqlite3") :
        self.db_path = db_path
        
    def get_connection(self) :
        # Memastikan Folder Database tersedia
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        
        # Mengaktifkan Dukungan Relasi Foreign Key Di SQLite
        conn.execute("PRAGMA foreign_keys = ON;")
        
        # Mengembalikan baris Data dalam bentuk dictionary-like (akses via nama kolom)
        conn.row_factory = sqlite3.Row
        return conn