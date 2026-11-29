from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

messages = [
    {"role": "user", "content": "Explain Spring Boot in simple words"},
]

response = client.chat.completions.create(
    model="gpt-5-nano",
    messages=messages,
)

answer = response.choices[0].message.content

print(answer)