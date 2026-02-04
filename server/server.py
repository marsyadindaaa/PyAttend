import socket
import threading
from datetime import datetime
from smtp_service import kirim_email

HOST = '127.0.0.1'
PORT = 65432

def handle_client(conn, addr):
    try:
        data = conn.recv(1024).decode()
        npm, nama, email, status = data.split("|")

        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        catatan = f"{waktu} | {npm} | {nama} | {status}\n"

        with open("../data/presensi.txt", "a") as file:
            file.write(catatan)

        kirim_email(email, nama, status)

        conn.send("Presensi berhasil dicatat & email dikirim".encode())

    except Exception as e:
        conn.send(f"Terjadi kesalahan: {e}".encode())
    finally:
        conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER AKTIF] {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
