from openai import OpenAI

ollama_client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

response = ollama_client.chat.completions.create(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "What is Java?"
        }
    ]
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
    ollama_client,
    "llama3.2:1b",
    "What is Java?"
)

print(answer)
# print(response.choices[0].message.content)