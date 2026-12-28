import re 
import random
print("Regular Expression module imported successfully!")
# Chatbot Responses

responses = {
    "greeting": "Hello! How can I help you?",

    "python": "Python is a popular programming language.",

    "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",

    "internship": "An internship helps students gain practical knowledge and real-world experience.",

    "goodbye": "Goodbye! Have a great day!",

    "about": "I am a Rule-Based Chatbot developed using Python.",

    "help": "I can help you with Python, AI, Generative AI"" and internship-related questions.",
    
    "thanks": "You're welcome! I am happy to help you.",
}

# Keyword Mapping

keyword_mapping = {

    "greeting": [
        r"\bhello\b",
        r"\bhi\b",
        r"\bhey\b"
    ],

    "python": [
        r"\bpython\b",
        r"\bprogramming\b",
        r"\bcode\b"
    ],

    "ai": [
        r"\bartificial intelligence\b",
        r"\bai\b",
        r"\bgenerative ai\b"
    ],

    "internship": [
        r"\binternship\b",
        r"\btraining\b",
        r"\bcareer\b"
    ],

    "goodbye": [
        r"\bbye\b",
        r"\bgoodbye\b",
        r"\bexit\b"
    ],
    
    
    "about": [r"\byour name\b", r"\bwho are you\b", r"\babout you\b"],
    "help": [r"\bhelp\b", r"\bwhat can you do\b"],
    "thanks": [r"\bthank you\b", r"\bthanks\b"],
}

# Intent Recognition Function

def recognize_intent(user_input):

    user_input = user_input.lower()

    for intent, patterns in keyword_mapping.items():

        for pattern in patterns:

            if re.search(pattern, user_input):

                return intent

    return "unknown"


# Testing Intent Recognition

print(recognize_intent("Hello"))
print(recognize_intent("I want to learn Python"))
print(recognize_intent("Tell me about AI"))
print(recognize_intent("I need an internship"))
print(recognize_intent("What is your favourite movie?"))

# Fallback Responses

fallback_responses = [

    "Sorry, I didn't understand that.",

    "Could you please ask in a different way?",

    "I am still learning. Please ask me about Python, AI, or internship.",

    "Sorry! I don't have an answer for that question."
]


# Response Generation Function

def get_response(user_input):

    intent = recognize_intent(user_input)

    if intent == "unknown":

        return random.choice(fallback_responses)

    return responses[intent]


# Testing Response Generation

print(get_response("Hello"))
print(get_response("Tell me about Python"))
print(get_response("What is AI?"))
print(get_response("I need internship"))
print(get_response("Tell me about movies"))

# Main Chatbot Function

def chatbot():

    print("=" * 45)
    print("       WELCOME TO RULE-BASED CHATBOT")
    print("=" * 45)

    print("Chatbot: Hello! How can I help you?")
    print("Chatbot: Ask me about Python, AI or Internship.")
    print("Chatbot: Type 'bye' to exit.")

    while True:

        user_input = input("\nYou: ").strip()

        if not user_input:
            print("Chatbot: Please enter a message.")
            continue

        intent = recognize_intent(user_input)

        if intent == "goodbye":
            print("Chatbot:", responses["goodbye"])
            break

        response = get_response(user_input)
        print("Chatbot:", response)

# Start the Chatbot

if __name__ == "__main__":
    chatbot()

