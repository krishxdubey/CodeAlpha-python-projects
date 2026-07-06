
def chatbot():
    print("=" * 50)
    print("🤖 Welcome to Basic Chatbot!")
    print("Type 'bye' anytime to exit.")
    print("=" * 50)

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm doing great! Thanks for asking.")

        elif user == "what is your name":
            print("Bot: My name is sira.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "thank you" or user == "thanks":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

# Start the chatbot
chatbot()