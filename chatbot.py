from transformers import pipeline

def main():
    chatbot = pipeline(
        "text2text-generation",
        model="facebook/blenderbot-400M-distill",
        max_new_tokens=150
    )

    print("Type 'exit' to quit")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        response = chatbot(user_input)
        print("Bot:", response[0]["generated_text"])

if __name__ == "__main__":
    main()
