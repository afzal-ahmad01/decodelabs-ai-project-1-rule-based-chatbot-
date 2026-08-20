"""
DecodeLabs - Artificial Intelligence Internship
Project 1: Rule-Based AI Chatbot

Description:
    A simple rule-based chatbot that uses if/elif/else logic
    and a continuous loop to simulate basic human interaction.

Author: Afzal Ahmad
Project: AI Internship - Project 1
"""

from datetime import datetime



BOT_NAME = "Nova"


def get_greeting_response():
    """Return a greeting response."""
    return (
        f"Hello! 👋 I'm {BOT_NAME}, your rule-based AI chatbot.\n"
        "How can I help you today?"
    )


def get_time_response():
    """Return the current system time."""
    current_time = datetime.now().strftime("%I:%M %p")
    return f"The current time is {current_time}."


def get_date_response():
    """Return the current system date."""
    current_date = datetime.now().strftime("%A, %d %B %Y")
    return f"Today's date is {current_date}."


def get_help_response():
    """Return the list of supported commands."""
    return (
        "\nYou can try asking me:\n"
        "  • hello / hi / hey\n"
        "  • how are you\n"
        "  • what is your name\n"
        "  • what is AI\n"
        "  • what is Python\n"
        "  • what can you do\n"
        "  • time\n"
        "  • date\n"
        "  • help\n"
        "  • bye / exit / quit\n"
    )


def chatbot_response(user_input):
    """
    Process user input and return a rule-based response.

    This function intentionally uses explicit conditional
    logic rather than machine learning.
    """

    # Convert input to lowercase and remove extra spaces
    message = user_input.strip().lower()

    # Empty input
    if not message:
        return "Please type something so I can respond."

    elif message in ("hello", "hi", "hey", "hello there"):
        return get_greeting_response()

    elif message in (
        "how are you",
        "how are you?",
        "how are u",
        "how r you"
    ):
        return (
            "I'm doing great! 😊\n"
            "I'm a rule-based chatbot, so my responses "
            "are controlled by predefined rules."
        )

    elif message in (
        "what is your name",
        "what's your name",
        "who are you",
        "your name"
    ):
        return (
            f"My name is {BOT_NAME}. 🤖\n"
            "I'm a Rule-Based AI Chatbot created using Python."
        )

    elif message in (
        "what is ai",
        "what is artificial intelligence",
        "define ai"
    ):
        return (
            "AI stands for Artificial Intelligence. "
            "It refers to computer systems designed to perform "
            "tasks that normally require human-like intelligence."
        )

    elif message in (
        "what is python",
        "define python",
        "tell me about python"
    ):
        return (
            "Python is a high-level programming language known "
            "for its simple syntax and wide range of applications."
        )

    elif message in (
        "what can you do",
        "what do you do",
        "your capabilities"
    ):
        return (
            "I can respond to predefined questions using "
            "if/elif/else rules. I can talk about AI, Python, "
            "the current date and time, and basic greetings."
        )


    elif message in (
        "time",
        "what is the time",
        "what time is it",
        "current time"
    ):
        return get_time_response()


    elif message in (
        "date",
        "what is the date",
        "what's the date",
        "today's date",
        "today date"
    ):
        return get_date_response()

    elif message in (
        "help",
        "commands",
        "menu"
    ):
        return get_help_response()


    elif message in (
        "bye",
        "goodbye",
        "exit",
        "quit"
    ):
        return (
            "Goodbye! 👋\n"
            "Thanks for chatting with me. Have a great day!"
        )


    else:
        return (
            "I'm sorry, I don't understand that yet. 🤔\n"
            "Type 'help' to see what I can respond to."
        )


def main():
    """Start and continuously run the chatbot."""

    print("=" * 60)
    print("           RULE-BASED AI CHATBOT")
    print("=" * 60)
    print(f"🤖 {BOT_NAME}: Hello! Welcome to my chatbot.")
    print("Type 'help' to see available commands.")
    print("Type 'bye', 'exit', or 'quit' to end the conversation.")
    print("=" * 60)

    while True:

        try:
            user_input = input("\nYou: ")

            response = chatbot_response(user_input)

            print(f"{BOT_NAME}: {response}")

            
            if user_input.strip().lower() in (
                "bye",
                "goodbye",
                "exit",
                "quit"
            ):
                break

        except KeyboardInterrupt:
            print(f"\n\n{BOT_NAME}: Goodbye! 👋")
            break

        except EOFError:
            print(f"\n\n{BOT_NAME}: Goodbye! 👋")
            break

        except Exception as error:
            print(f"{BOT_NAME}: Something went wrong: {error}")



if __name__ == "__main__":
    main()