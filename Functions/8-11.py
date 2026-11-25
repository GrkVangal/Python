
def show_messages(messages):
    # Print text messages
    for message in messages:
        print(message)


def send_messages(messages, sent_messages):
    # Print messages and move them to another list
    while messages:
        message = messages.pop()
        print(message)
        sent_messages.append(message)


messages = ['Hi', 'How are you?', 'Hello, there!']
sent_messages = []

send_messages(messages[:], sent_messages)
print(messages)
print(sent_messages)
