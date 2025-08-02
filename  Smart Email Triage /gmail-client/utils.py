def extract_email_body(email_msg):
    """Extract plain text from multipart or simple email."""
    if email_msg.is_multipart():
        for part in email_msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))
            if content_type == 'text/plain' and 'attachment' not in content_disposition:
                return part.get_payload(decode=True).decode(errors='ignore')
    else:
        return email_msg.get_payload(decode=True).decode(errors='ignore')
    return ""
