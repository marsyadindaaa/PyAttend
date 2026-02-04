from ftplib import FTP
import time
import datetime

FTP_HOST = "ftp.server.com"
FTP_USER = "username"
FTP_PASS = "password"

def backup_presensi():
    ftp = FTP(FTP_HOST)
    ftp.login(FTP_USER, FTP_PASS)

    tanggal = datetime.datetime.now().strftime("%Y-%m-%d")
    nama_file = f"presensi_backup_{tanggal}.txt"

    with open("../data/presensi.txt", "rb") as file:
        ftp.storbinary(f"STOR {nama_file}", file)

    ftp.quit()
    print("[FTP] Backup harian sukses")

while True:
    backup_presensi()
    time.sleep(86400)  # 1 hari
