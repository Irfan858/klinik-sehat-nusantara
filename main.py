import tkinter as tk
from controllers.auth_controller import AuthController

def main():
    root = tk.Tk()
    root.title('Sistem Informasi Rekam Medis - "Klinik Sehat Nusantara"')
    root.geometry("800x520")
    root.minsize(700, 480)
    
    # Inisialisasi Controller Utama dan Tampilkan Halaman Login
    app_controller = AuthController(root)
    app_controller.tampilkan_login()
    
    root.mainloop()

if __name__ == "__main__":
    main()