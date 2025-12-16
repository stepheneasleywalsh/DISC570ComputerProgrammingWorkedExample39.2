import imaplib
import email

GMAIL_ADDRESS = "PRIVATE"
APP_PASSWORD = "PRIVATE"

with imaplib.IMAP4_SSL("imap.gmail.com") as imap:
    imap.login(GMAIL_ADDRESS, APP_PASSWORD)
    imap.select("INBOX")
    status, data = imap.search(None, "ALL")
    latest_id = data[0].split()[-1]
    status, msg_data = imap.fetch(latest_id, "(RFC822)")
    msg = email.message_from_bytes(msg_data[0][1])
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                print(part.get_payload(decode=True).decode())
                break
    else:
        print(msg.get_payload(decode=True).decode())