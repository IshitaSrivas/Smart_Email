import json
import os
from collections import defaultdict

class ConversationMemory:
    def __init__(self, storage_file='conversation_memory.json'):
        self.storage_file = storage_file
        self.memory = defaultdict(list)  # key: thread_id, value: list of emails

        if os.path.exists(self.storage_file):
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                    # JSON keys will be strings, so just assign
                    self.memory.update(data)
                except json.JSONDecodeError:
                    self.memory = defaultdict(list)

    def add_email(self, thread_id: str, email: dict):
        """Add an email to the conversation memory."""
        self.memory[thread_id].append(email)
        self._save()

    def get_conversation(self, thread_id: str):
        """Get conversation history for the thread."""
        return self.memory.get(thread_id, [])

    def clear_memory(self):
        """Clear all conversation memory."""
        self.memory = defaultdict(list)
        self._save()

    def _save(self):
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(self.memory, f, indent=2, ensure_ascii=False)
