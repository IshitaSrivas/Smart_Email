from .model import Mistral7BAgent
from .prompts import SUMMARY_PROMPT, CLASSIFY_PROMPT, REPLY_PROMPT

class EmailAgent:
    def __init__(self, memory=None):
        self.llm = Mistral7BAgent()
        self.memory = memory

    def summarize(self, email):
        prompt = SUMMARY_PROMPT.format(from_=email['from'], subject=email['subject'], body=email['body'])
        return self.llm.generate(prompt, max_tokens=100)

    def classify_urgency(self, email):
        prompt = CLASSIFY_PROMPT.format(from_=email['from'], subject=email['subject'], body=email['body'])
        return self.llm.generate(prompt, max_tokens=10).strip()

    def generate_reply(self, email):
        # Get conversation history context from memory
        context_text = ""
        if self.memory:
            thread_id = email.get('thread_id')
            context_emails = self.memory.get_conversation(thread_id)
            context_text = "\n\n".join(
                [f"From: {e['from']}\nSubject: {e['subject']}\nBody: {e['body']}" for e in context_emails]
            )

        prompt = ""
        if context_text:
            prompt += f"Given the following conversation history:\n{context_text}\n\n"
        prompt += f"Write a professional reply to the last email below:\n\n"
        prompt += f"From: {email['from']}\nSubject: {email['subject']}\nBody: {email['body']}\n\nReply:"

        return self.llm.generate(prompt, max_tokens=150)

    def full_pipeline(self, email):
        summary = self.summarize(email)
        urgency = self.classify_urgency(email)
        reply = self.generate_reply(email)
        return {
            'summary': summary,
            'urgency': urgency,
            'reply': reply
        }
