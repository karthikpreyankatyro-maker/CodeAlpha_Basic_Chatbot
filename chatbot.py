print("=" * 45)
print("🤖 Welcome to FriendlyBot!")
print("Type 'help' to see what you can ask.")
print("Type 'bye' to exit.")
print("=" * 45)

while True:
    user_input = input("\nYou: ").lower().strip()

    # Greetings
    if user_input in ["hello", "hi", "hey", "hii"]:
        print("🤖 Bot: Hello! Nice to meet you 😊")

    elif user_input in ["good morning", "morning"]:
        print("🤖 Bot: Good morning! Have a wonderful day ☀️")

    elif user_input in ["good evening", "evening"]:
        print("🤖 Bot: Good evening! Hope you had a great day 🌆")

    # Basic conversation
    elif user_input in ["how are you", "how are you?"]:
        print("🤖 Bot: I'm doing great! Thanks for asking. How are you?")

    elif user_input in ["i am fine", "i'm fine", "good", "great"]:
        print("🤖 Bot: That's wonderful to hear! 😊")

    elif user_input in ["what is your name", "what's your name"]:
        print("🤖 Bot: My name is FriendlyBot! 🤖")

    elif user_input in ["who created you", "who made you"]:
        print("🤖 Bot: I was created as a Python internship project!")

    # Interests
    elif user_input in ["what can you do", "help"]:
        print("""
🤖 Bot: You can ask me:
   • hello
   • how are you
   • what is your name
   • who created you
   • tell me a joke
   • motivate me
   • python
   • coding
   • internship
   • thank you
   • bye
""")

    elif user_input in ["tell me a joke", "joke"]:
        print("🤖 Bot: Why do programmers prefer dark mode?")
        print("        Because light attracts bugs! 😂")

    elif user_input in ["motivate me", "motivation"]:
        print("🤖 Bot: Every expert was once a beginner. Keep learning and never give up! 💪")

    elif user_input == "python":
        print("🤖 Bot: Python is a popular and beginner-friendly programming language 🐍")

    elif user_input == "coding":
        print("🤖 Bot: Coding is the process of giving instructions to a computer using a programming language!")

    elif user_input == "internship":
        print("🤖 Bot: Internships help you gain practical experience and improve your skills 🚀")

    # Thanks
    elif user_input in ["thank you", "thanks", "thank you so much"]:
        print("🤖 Bot: You're welcome! 😊")

    # Exit
    elif user_input in ["bye", "goodbye", "exit"]:
        print("🤖 Bot: Goodbye! It was nice chatting with you 👋")
        break

    # Unknown input
    else:
        print("🤖 Bot: Sorry, I don't understand that yet.")
        print("        Type 'help' to see what you can ask.")