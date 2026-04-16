# Simple Rule-Based Chatbot

from datetime import datetime

def chatbot_reply(user_text):
    text = user_text.lower().strip()

    if text in ["hi", "hello", "hey"]:
        return "Hello! How can I help you today?"
    elif "your name" in text:
        return "I am a Rule-Based Chatbot."
    elif "time" in text:
        return "Current time is " + datetime.now().strftime("%I:%M %p")
    elif "date" in text:
        return "Today's date is " + datetime.now().strftime("%d-%m-%Y")
    elif "how are you" in text:
        return "I am doing great. Thank you for asking!"
    elif "help" in text:
        return "You can ask me about time, date, my name, or greet me."
    elif text == "bye":
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I did not understand that."

print("=" * 35)
print(" Welcome to Simple Chatbot ")
print(" Type 'bye' to exit ")
print("=" * 35)

while True:
    user_input = input("You: ")
    response = chatbot_reply(user_input)
    print("Bot:", response)
    if user_input.lower().strip() == "bye":
        break
