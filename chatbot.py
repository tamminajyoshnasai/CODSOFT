print("===================================")
print("      Welcome to AI Chatbot")
print("Type 'bye' to exit the chatbot")
print("===================================")

while True:

    user = input("You: ").lower()

    if user == "hello":
        print("Bot: Hi! How can I help you?")

    elif user == "hi":
        print("Bot: Hello Sai!")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Bot: I am a Rule-Based Chatbot.")

    elif user == "who created you":
        print("Bot: Sai created me using Python.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that.")