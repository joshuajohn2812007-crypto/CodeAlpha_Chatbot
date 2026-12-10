REPLIES = {
    "hello": "Hi there!",
    "hi": "Hello!",
    "how are you": "I'm fine, thanks! How about you?",
    "what is your name": "I'm PyBot, a simple rule-based chatbot.",
    "help": "Try: hello, how are you, what is your name, bye",
    "thanks": "You're welcome!",
}


def get_reply(message):
    message = message.lower().strip()
    for keyword, reply in REPLIES.items():
        if keyword in message:
            return reply
    return "Sorry, I don't understand that. Type 'help' for options."


def main():
    print("PyBot: Hello! Type 'bye' to exit.")
    while True:
        user = input("You: ")
        if "bye" in user.lower():
            print("PyBot: Goodbye!")
            break
        print("PyBot:", get_reply(user))


if __name__ == "__main__":
    main()
