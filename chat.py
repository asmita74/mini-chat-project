messages = []

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        print("Exiting chat...")
        break

    elif user_input.lower() == "history":
        print("\nChat History:")

        if len(messages) == 0:
            print("No messages yet.")
        else:
            for msg in messages:
                print(msg)

        print()

    else:
        messages.append(user_input)
        print("Message stored.")