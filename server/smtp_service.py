import smtplib
from email.mime.text import MIMEText

EMAIL_PENGIRIM = "emailkamu@gmail.com"
PASSWORD_EMAIL = "APP_PASSWORD_GMAIL"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

def kirim_email(tujuan, nama, status):
    msg = MIMEText(f"""
Halo {nama},

Presensi Anda berhasil dicatat.

Status Kehadiran : {status}

Terima kasih.
PyAttend System
""")

    msg['Subject'] = "Notifikasi Presensi PyAttend"
    msg['From'] = EMAIL_PENGIRIM
    msg['To'] = tujuan

    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()
    server.login(EMAIL_PENGIRIM, PASSWORD_EMAIL)
    server.send_message(msg)
    server.quit()
