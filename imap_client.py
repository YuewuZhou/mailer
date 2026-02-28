import imaplib
import email
from email.header import decode_header
from datetime import datetime, timedelta

def yesterday_imap_date():
    return (datetime.now() - timedelta(days=1)).strftime("%d-%b-%Y")


def parse_email(msg):
    # Decode subject
    raw_subject = msg.get("Subject", "")
    decoded_subject, encoding = decode_header(raw_subject)[0]
    if isinstance(decoded_subject, bytes):
        subject = decoded_subject.decode(encoding or "utf-8", errors="ignore")
    else:
        subject = decoded_subject

    # Decode sender
    from_ = msg.get("From", "")

    # Extract body
    text_body = None
    html_body = None

    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            disposition = str(part.get("Content-Disposition"))

            # Skip attachments
            if "attachment" in disposition:
                continue

            if content_type == "text/plain":
                text_body = part.get_payload(decode=True).decode(errors="ignore")

            elif content_type == "text/html":
                html_body = part.get_payload(decode=True).decode(errors="ignore")
    else:
        # Not multipart
        content_type = msg.get_content_type()
        if content_type == "text/plain":
            text_body = msg.get_payload(decode=True).decode(errors="ignore")
        elif content_type == "text/html":
            html_body = msg.get_payload(decode=True).decode(errors="ignore")

    return {
        "subject": subject,
        "from": from_,
        "text": text_body,
        "html": html_body
    }

class IMAPClient:
    def __init__(self, host, user, password):
        self.host = host
        self.user = user
        self.password = password
        self.conn = None

    def connect(self):
        self.conn = imaplib.IMAP4_SSL(self.host)
        self.conn.login(self.user, self.password)
        self.conn.select("INBOX")

    def fetch_unread(self, sender=None, since=None, before=None, mark_read=True):
        criteria = ["UNSEEN"]

        # sender can be string or list
        if sender:
            if isinstance(sender, (list, tuple)):
                if len(sender) == 1:
                    criteria.append(f'FROM "{sender[0]}"')
                else:
                    senders = sender[:]
                    while len(senders) > 1:
                        a = senders.pop()
                        b = senders.pop()
                        block = f'OR FROM "{a}" FROM "{b}"'
                        senders.append(block)
                    criteria.append(senders[0])
            else:
                criteria.append(f'FROM "{sender}"')

        if since:
            criteria.append(f'SINCE "{since}"')

        if before:
            criteria.append(f'BEFORE "{before}"')

        search_query = " ".join(criteria)

        status, messages = self.conn.search(None, search_query)
        if status != "OK":
            return []

        email_ids = messages[0].split()
        results = []

        for eid in email_ids:
            status, msg_data = self.conn.fetch(eid, "(RFC822)")
            if status != "OK":
                continue

            msg = email.message_from_bytes(msg_data[0][1])
            results.append(msg)

            # Mark as read
            if mark_read:
                self.conn.store(eid, '+FLAGS', '\\Seen')

        return results
        