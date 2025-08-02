import base64
from email import message_from_bytes
from .utils import extract_email_body

def fetch_emails(service, max_results=10):
    results = service.users().messages().list(userId='me', maxResults=max_results).execute()
    messages = results.get('messages', [])
    emails = []
    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id'], format='raw').execute()
        raw_bytes = base64.urlsafe_b64decode(msg_data['raw'].encode('ASCII'))
        email_msg = message_from_bytes(raw_bytes)

        sender = email_msg['From']
        subject = email_msg['Subject']
        body = extract_email_body(email_msg)
        thread_id = msg_data.get('threadId', 'no-thread')

        emails.append({
            'thread_id': thread_id,
            'from': sender,
            'subject': subject,
            'body': body
        })
    return emails
