import imaplib
import email

def get_newest_email():
    with imaplib.IMAP4_SSL("imap.gmail.com") as imap:
        # Your Email Details ###############
        GMAIL_ADDRESS = "Your GMAIL"       #
        APP_PASSWORD = "Your APP PASSWORD" #
        ####################################
        imap.login(GMAIL_ADDRESS, APP_PASSWORD)
        imap.select("INBOX")
        status, data = imap.search(None, "ALL")
        latest_id = data[0].split()[-1]
        status, msg_data = imap.fetch(latest_id, "(RFC822)")
        msg = email.message_from_bytes(msg_data[0][1])
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    return(part.get_payload(decode=True).decode())
                    break
        else:
            return(msg.get_payload(decode=True).decode())


print(get_newest_email())
