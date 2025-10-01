import json
import os

class TeachingAssistantAI:
    def __init__(self, memory_file='memory.json'):
        self.memory_file = memory_file
        self.memory = self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, 'r') as f:
                return json.load(f)
        return {}

    def save_memory(self):
        with open(self.memory_file, 'w') as f:
            json.dump(self.memory, f)

    def remember(self, key, value):
        self.memory[key] = value
        self.save_memory()

    def recall(self, key):
        return self.memory.get(key, "I don't remember that yet.")

    def answer(self, question):
        # Simple keyword-based answer
        for key in self.memory:
            if key.lower() in question.lower():
                return f"Here's what I remember about '{key}': {self.memory[key]}"
        return "I'm not sure. Can you teach me?"

if __name__ == "__main__":
    ai = TeachingAssistantAI()
    print("Welcome to your AI Teaching Assistant!")
    while True:
        user_input = input("You: ")
        if user_input.lower().startswith("remember"):
            _, key, value = user_input.split(" ", 2)
            ai.remember(key, value)
            print(f"Assistant: I've remembered '{key}'.")
        elif user_input.lower().startswith("recall"):
            _, key = user_input.split(" ", 1)
            print(f"Assistant: {ai.recall(key)}")
        elif user_input.lower() == "exit":
            print("Assistant: Goodbye!")
            break
        else:
            print(f"Assistant: {ai.answer(user_input)}")