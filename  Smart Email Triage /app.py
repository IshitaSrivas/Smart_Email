import streamlit as st
from gmail_client.auth import authenticate_gmail
from gmail_client.fetcher import fetch_emails
from llm_agent.manager import EmailAgent
from storage.memory import ConversationMemory
from ui.components import email_expander

st.title("📧 AI Inbox Agent with Conversation Memory")

if "emails" not in st.session_state:
    st.session_state.emails = []

memory = ConversationMemory()
agent = EmailAgent(memory=memory)

if st.button("Fetch Emails"):
    service = authenticate_gmail()
    emails = fetch_emails(service, max_results=5)
    st.session_state.emails = emails
    # Add emails to conversation memory
    for email in emails:
        memory.add_email(email['thread_id'], email)
    st.success(f"Fetched {len(emails)} emails and updated conversation memory.")

for idx, email in enumerate(st.session_state.emails):
    email_expander(email, idx, agent)
