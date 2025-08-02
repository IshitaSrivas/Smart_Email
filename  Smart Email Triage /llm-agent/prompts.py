SUMMARY_PROMPT = """
Summarize this email concisely:

From: {from_}
Subject: {subject}
Body: {body}
"""

CLASSIFY_PROMPT = """
Classify the urgency of this email into one of these categories: Urgent, Normal, Low Priority.

Email:
From: {from_}
Subject: {subject}
Body: {body}

Urgency:
"""

REPLY_PROMPT = """
Write a professional and concise reply to this email.

Email:
From: {from_}
Subject: {subject}
Body: {body}

Reply:
"""
