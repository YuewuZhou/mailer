class Processor:
    def handle_message(self, msg):
        subject = msg.get("Subject", "")
        sender = msg.get("From", "")

        print(f"Processing email from {sender} with subject: {subject}")

        # Example: auto-reply
        return {
            "to": sender,
            "subject": f"Re: {subject}",
            "body": "Thanks for your message. This is an automated reply."
        }