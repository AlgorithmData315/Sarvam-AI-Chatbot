
import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

# Load API key
load_dotenv()

# Connect to Sarvam AI
client = SarvamAI(
    api_subscription_key=os.getenv("SARVAM_API_KEY")
)

print("\n================================")
print("       SARVAM AI CHATBOT")
print("================================")
print("Type 'exit' to close the chatbot.\n")

# Start chatbot
while True:

    # Get question from user
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    # Send question to Sarvam AI
    response = client.chat.completions_v2(
        model="sarvam-105b",
        messages=[
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    # Display AI response
    answer = response.choices[0].message.content

    print("\nSarvam AI:", answer)
    print()
