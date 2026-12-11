
from ai_assistant import chat_with_assistant

print("AI Support Ticket Assistant")
print("Type 'exit' to stop.\n")

chat = None

while True:
    user_message = input("You: ")

    if user_message.lower() == "exit":
        break

    try:
        reply, chat = chat_with_assistant(user_message, chat)
        print("\nAssistant:", reply, "\n")

    except Exception as e:
        print("\nError:", e, "\n")
