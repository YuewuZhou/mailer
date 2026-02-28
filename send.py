import time

from config import Config
from smtp_client import SMTPClient

def send(email = 'yzhou50@gmail.com', subject = 'Testing', body = 'Testing 123'):
    smtp = SMTPClient(Config.SMTP_HOST, Config.SMTP_USER, Config.SMTP_PASS)

    smtp.send_mail(email,subject,body)
    
    print(f"Sent email to {email} with subject '{subject}' and body '{body}'")

if __name__ == "__main__":
    for i in range(5):
        send('nickzhou22@outlook.com', f'Trivia {i}', f'What is the capital of France? {i}')
        time.sleep(10)
