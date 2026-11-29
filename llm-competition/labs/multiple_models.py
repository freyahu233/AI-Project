from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

openai_client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def call_llm(client, model, question):

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response.choices[0].message.content

answer = call_llm(
    openai_client,
    "gpt-5-nano",
    "What is Spring Boot?"
)

print(answer)