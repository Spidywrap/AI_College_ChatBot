import json

# Load dataset
with open("faq_data.json") as f:
    data = json.load(f)

# Function to get best response
def get_response(user_input):
    user_input = user_input.lower()

    best_match = None
    max_match = 0

    for item in data:
        words = item["question"].split()
        match_count = 0

        for word in words:
            if word in user_input:
                match_count += 1

        if match_count > max_match:
            max_match = match_count
            best_match = item

    if best_match and max_match > 0:
        return best_match["answer"]

    return "Sorry, I didn't understand your query."

# Chat loop
print("🤖 College Enquiry Chatbot (type 'exit' to stop)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Thank you! Have a nice day 😊")
        break

    response = get_response(user_input)
    print("Bot:", response)