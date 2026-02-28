import smtplib
from email.mime.text import MIMEText

class SMTPClient:
    def __init__(self, host, user, password):
        self.host = host
        self.user = user
        self.password = password

    def send_mail(self, to_addr, subject, body):
        msg = MIMEText(body)
        msg["From"] = self.user
        msg["To"] = to_addr
        msg["Subject"] = subject

        with smtplib.SMTP_SSL(self.host) as server:
            server.login(self.user, self.password)
            server.sendmail(self.user, [to_addr], msg.as_string())