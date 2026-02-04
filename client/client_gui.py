import socket
import tkinter as tk
from tkinter import messagebox

HOST = '127.0.0.1'
PORT = 65432

def kirim_presensi():
    npm = entry_npm.get()
    nama = entry_nama.get()
    email = entry_email.get()
    status = status_var.get()

    if not npm or not nama or not email:
        messagebox.showwarning("Peringatan", "Semua field wajib diisi")
        return

    data = f"{npm}|{nama}|{email}|{status}"

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect((HOST, PORT))
        client.send(data.encode())

        respon = client.recv(1024).decode()
        messagebox.showinfo("Info", respon)

        client.close()
        entry_npm.delete(0, tk.END)
        entry_nama.delete(0, tk.END)
        entry_email.delete(0, tk.END)

    except:
        messagebox.showerror("Error", "Gagal terhubung ke server")

# ===== GUI =====
app = tk.Tk()
app.title("PyAttend - Presensi Mahasiswa")
app.geometry("350x350")
app.resizable(False, False)

tk.Label(app, text="PYATTEND", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(app, text="NPM").pack()
entry_npm = tk.Entry(app)
entry_npm.pack()

tk.Label(app, text="Nama").pack()
entry_nama = tk.Entry(app)
entry_nama.pack()

tk.Label(app, text="Email").pack()
entry_email = tk.Entry(app)
entry_email.pack()

tk.Label(app, text="Status Kehadiran").pack()
status_var = tk.StringVar(value="H")

tk.Radiobutton(app, text="Hadir", variable=status_var, value="H").pack()
tk.Radiobutton(app, text="Izin", variable=status_var, value="I").pack()
tk.Radiobutton(app, text="Alfa", variable=status_var, value="A").pack()

tk.Button(app, text="Submit Presensi", command=kirim_presensi,
          bg="#4CAF50", fg="white").pack(pady=15)

app.mainloop()
