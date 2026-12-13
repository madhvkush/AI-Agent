# filename : 3_1_assistantWithMemory.py
from openai import OpenAI
from dotenv import load_dotenv
import os
# Load configuration
load_dotenv()
# Create AI client
client = OpenAI(
base_url=os.getenv("BASE_URL"),
api_key=os.getenv("API_KEY")
)
print("=" * 40)
print(" My AI Assistant")
print("=" * 40)
messagesList=[] # Declare a list which will store the conversation
while True:
	user_input = input("\nYou : ")
	messagesList.append({"role": "user", "content": user_input}) # store the user question into list
	if user_input.lower() == "quit":
		print("\nAI : Goodbye! Have a great day.")
		break
	response = client.chat.completions.create(
		model=os.getenv("MODEL"),
		messages=messagesList
	)
	messagesList.append({"role": "assistant", "content": response.choices[0].message.content}) # store the AI response into list
	print("\nAI :", response.choices[0].message.content)