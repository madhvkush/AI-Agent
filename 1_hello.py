# filename : 1_hello.py
import os
from openai import OpenAI
from dotenv import load_dotenv

#load configuration from .env file
load_dotenv()

#Create a client that communicate with Ollama using the OpenAI API
client = OpenAI(
	base_url=os.getenv("BASE_URL"),
	api_key=os.getenv("API_KEY")
)

# send a request (questions) to the model(LLM) and get a response
response = client.chat.completions.create(
	model=os.getenv("MODEL"),
	messages=[
		# {"role": "user", "content": "What is Artificial Intelligence?"},
		# {"role": "user", "content": "What is the capital of France?"},
		# {"role": "user", "content": "What is the largest mammal on Earth?"},
		# {"role": "user", "content": "How many planets are in our solar system?"}
		{"role": "user", "content": "Write a poem about rain in Hindi language."}
	]
)

# print the response from the model (LLM)
print(response.choices[0].message.content)