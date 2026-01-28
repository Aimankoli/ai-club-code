#   pip install openai
#   pip install python-dotenv
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # load environment variables from .env file
API_KEY = os.getenv("OPENAI_API_KEY")  # load key from environment variable

#print(API_KEY)
#DO NOT SHARE YOUR API KEY!!

client = OpenAI(api_key=API_KEY)  # pass key to client

TEMPERATURE = 0.7  # change this: 0 = deterministic, 1 = creative

response = client.chat.completions.create(
    model="gpt-4o-mini",  # cheap and fast model
    temperature=TEMPERATURE,
    messages=[{"role": "user", "content": "Hello, who are you?"}]  # your prompt here
)

print(response.choices) #good to understand structure of how openAI gives the result

print(response.choices[0].message.content)  # print the model's reply
