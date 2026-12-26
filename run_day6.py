from chat import new_history, chat

print("1 = Full memory")
print("2 = Trimmed memory (last 4 messages)")
choice = input("Choose 1 or 2: ")

keep_last = None if choice == "1" else 4
history = new_history()

print("\nStudyBuddy ready. Type quit to stop.\n")

while True:
    user_text = input("You: ")
    if user_text.lower() == "quit":
        break

    reply, history = chat(history, user_text, keep_last=keep_last)
    print(f"\nStudyBuddy: {reply}\n")
    print(f"[Messages in history: {len(history)}]\n")