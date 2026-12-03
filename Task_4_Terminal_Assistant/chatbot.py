
import json

def load_faq():
    try:
        with open("faq.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: faq.json file not found.")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid FAQ file format.")
        return None


def get_response(user_input, data):
    message = user_input.lower().strip()

    if message in ["exit", "quit", "bye"]:
        return "Goodbye! Have a great day!"

    if message == "help":
        return "Available commands: hello, help, questions about Python, internship, and exit."

    for greeting in data["greetings"]:
        if message == greeting:
            return "Hello! Welcome to your Interactive Terminal Assistant. How can I help you?"

    for faq in data["faqs"]:
        for keyword in faq["keywords"]:
            if keyword in message:
                return faq["response"]

    return "Sorry, I don't understand that question. Please try asking something else."


def start_chatbot():
    data = load_faq()

    if data is None:
        return

    print("\n====================================")
    print("   INTERACTIVE TERMINAL ASSISTANT")
    print("====================================")
    print("Type 'help' for commands.")
    print("Type 'exit' to stop the assistant.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            print("Assistant: Please enter a message.\n")
            continue

        response = get_response(user_input, data)
        print("Assistant:", response, "\n")

        if user_input.lower().strip() in ["exit", "quit", "bye"]:
            break


if __name__ == "__main__":
    start_chatbot()
