import streamlit as st

def email_expander(email, index, agent):
    with st.expander(f"Email #{index+1}: {email['subject']} from {email['from']}"):
        st.write(email['body'])

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button(f"Summarize #{index}"):
                summary = agent.summarize(email)
                st.markdown(f"**Summary:** {summary}")

        with col2:
            if st.button(f"Urgency #{index}"):
                urgency = agent.classify_urgency(email)
                st.markdown(f"**Urgency:** {urgency}")

        with col3:
            if st.button(f"Reply #{index}"):
                reply = agent.generate_reply(email)
                st.markdown(f"**Suggested Reply:**\n\n{reply}")
