
import random
import re
from datetime import datetime


# ── Response rules: each key is a regex pattern ─────────
RESPONSE_RULES = {
    # Greetings
    r"\b(hello|hi|hey|howdy|greetings)\b": [
        "Hi there! How can I help you today?",
        "Hello! Great to see you!",
        "Hey! What's up?",
    ],
    # How are you
    r"\b(how are you|how('re| are) you doing|how do you do)\b": [
        "I'm doing great, thanks for asking! How about you?",
        "All good on my end! How can I assist you?",
        "Feeling fantastic! What can I do for you?",
    ],
    # Name
    r"\b(what('s| is) your name|who are you|tell me your name)\b": [
        "I'm AlphaBot, your Python chatbot built for CodeAlpha!",
        "My name is AlphaBot — nice to meet you!",
    ],
    # Age
    r"\b(how old are you|what('s| is) your age)\b": [
        "I was born during the CodeAlpha internship, so I'm pretty young!",
        "Age is just a number — I'm ageless code!",
    ],
    # Creator
    r"\b(who (made|created|built|programmed) you|who('s| is) your (creator|developer))\b": [
        "I was built by an intern at CodeAlpha as part of a Python project!",
        "A Python developer created me during their CodeAlpha internship.",
    ],
    # Capabilities
    r"\b(what can you do|help me|what do you do)\b": [
        "I can chat with you, answer basic questions, and keep you company!",
        "I'm a simple rule-based chatbot. Ask me anything — I'll do my best!",
    ],
    # Time / Date
    r"\b(what('s| is) the (time|clock)|current time)\b": [
        f"It is currently {datetime.now().strftime('%I:%M %p')}.",
    ],
    r"\b(what('s| is) (today's |the )?date|what day is it)\b": [
        f"Today is {datetime.now().strftime('%A, %d %B %Y')}.",
    ],
    # Jokes
    r"\b(tell me a joke|joke|make me laugh|be funny)\b": [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the Python programmer get glasses? Because he couldn't C!",
        "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads.",
    ],
    # Weather (canned response)
    r"\b(weather|temperature|forecast|raining|sunny)\b": [
        "I don't have access to live weather data, but I hope it's sunny wherever you are!",
        "Check weather.com for the latest forecast. I'm just a chatbot!",
    ],
    # Python
    r"\b(python|programming|coding|developer)\b": [
        "Python is awesome! It's one of the most popular languages in the world.",
        "I love Python — it's clean, readable, and incredibly powerful!",
    ],
    # CodeAlpha
    r"\b(codealpha|code alpha|internship)\b": [
        "CodeAlpha is a great platform for learning real-world development skills!",
        "I was built during a CodeAlpha internship. It's been an amazing experience!",
    ],
    # Thank you
    r"\b(thank(s| you)|thx|ty)\b": [
        "You're welcome! Happy to help.",
        "Anytime! That's what I'm here for.",
        "My pleasure!",
    ],
    # Goodbye
    r"\b(bye|goodbye|see you|take care|exit|quit)\b": [
        "Goodbye! Have a wonderful day!",
        "See you later! Take care.",
        "Bye! Come back anytime.",
    ],
    # Affirmations
    r"\b(yes|yeah|yep|sure|absolutely|of course)\b": [
        "Great! How can I assist further?",
        "Awesome! What else would you like to know?",
    ],
    # Negations
    r"\b(no|nope|nah|not really)\b": [
        "No worries at all! Let me know if you need anything.",
        "Okay, no problem! Is there something else I can help with?",
    ],
    # How's life / small talk
    r"\b(how('s| is) (life|things|everything))\b": [
        "Life is good! Just here chatting with you.",
        "Things are going great! What about you?",
    ],
    # Compliments to bot
    r"\b(good bot|you('re| are) (good|great|awesome|smart|cool))\b": [
        "Aww, thank you! You just made my circuits happy!",
        "That's so kind of you! You're pretty great yourself.",
    ],
}

# Fallback responses when nothing matches
FALLBACK_RESPONSES = [
    "Hmm, I'm not sure I understand. Could you rephrase that?",
    "Interesting! Tell me more.",
    "I'm still learning. Could you try asking differently?",
    "That's a bit beyond my current knowledge. Try something else!",
    "I didn't quite get that. Can you say it another way?",
]


def display_banner():
    """Print the chatbot welcome banner."""
    print("\n" + "=" * 55)
    print("         ALPHABOT -- CodeAlpha Python Chatbot")
    print("=" * 55)
    print("  Hello! I'm AlphaBot, your friendly Python chatbot.")
    print("  Type 'bye' or 'quit' to exit the conversation.")
    print("=" * 55 + "\n")


def get_response(user_input: str) -> str:
    """
    Match the user's input against regex rules and return a response.
    Falls back to a random fallback message if no rule matches.
    """
    cleaned = user_input.lower().strip()

    for pattern, responses in RESPONSE_RULES.items():
        if re.search(pattern, cleaned):
            return random.choice(responses)

    return random.choice(FALLBACK_RESPONSES)


def is_exit_command(user_input: str) -> bool:
    """Return True if the user wants to exit the chat."""
    exit_words = ("bye", "goodbye", "see you", "take care", "exit", "quit")
    return any(word in user_input.lower() for word in exit_words)


def chat():
    """Main chat loop — reads user input and prints bot responses."""
    display_banner()
    message_count = 0

    while True:
        try:
            user_input = input("  You    : ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n  AlphaBot: Goodbye! Have a great day!")
            break

        if not user_input:
            print("  AlphaBot: Please type something!\n")
            continue

        response = get_response(user_input)
        print(f"  AlphaBot: {response}\n")
        message_count += 1

        if is_exit_command(user_input):
            print(f"  [Chat ended — {message_count} messages exchanged]\n")
            break


def main():
    """Entry point."""
    chat()


if __name__ == "__main__":
    main()
