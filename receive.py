import time
from config import Config
from imap_client import IMAPClient, yesterday_imap_date, parse_email
from smtp_client import SMTPClient
from processor import Processor

def main():
    imap = IMAPClient(Config.IMAP_HOST, Config.IMAP_USER, Config.IMAP_PASS)
    # smtp = SMTPClient(Config.SMTP_HOST, Config.SMTP_USER, Config.SMTP_PASS)
    # processor = Processor()

    imap.connect()

    print("Mail service started...")

    while True:
        messages = imap.fetch_unread(sender=['nickzhou22@outlook.com'])

        for msg in messages:
            parsed = parse_email(msg)
            print("Subject:", parsed["subject"])
            print("From:", parsed["from"])
            print("Text Body:", parsed["text"])
            
        time.sleep(Config.POLL_INTERVAL)

if __name__ == "__main__":
    main()