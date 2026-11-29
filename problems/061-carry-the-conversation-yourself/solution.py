class Chat:
    """A conversation with a model."""

    def __init__(self, llm, system):
        self.llm = llm
        self.system = system
        self.messages = []

    def send(self, text):
        """Send the user's message. Return the model's reply."""
        message = {"role": "user", "content": text}
        messages = list(self.messages)
        messages.append(message)
        response = self.llm.messages.create(
            system=self.system,
            messages=messages,
            max_tokens=300,
        )
        self.messages = messages
        self.messages.append({'role': 'assistant', 'content': response.text})
        return response.text
