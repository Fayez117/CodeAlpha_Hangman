def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi..!"
    elif "how are you" in user_input:
        return "I am fine."
    elif "whats up" in user_input:
        return "Nothing new..!"
    elif "bye" in user_input:
        return "GoodBye..!"
    else:
        return "I couldn't understand what you said..!"
    
def main():
    print("CHAT-BOT: Greetings...! I am a simple rule-based chatbot.")

    while True:
        user_input = input("YOU: ")
        response = chatbot_response(user_input)
        print("CHATBOT:",response)

        if "bye" in user_input.lower():
            break

if __name__ == "__main__":
    main()

            