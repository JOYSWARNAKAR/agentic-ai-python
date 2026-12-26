import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
     base_url="https://openrouter.ai/api/v1",
     api_key=os.getenv("OPENROUTER_API_KEY")
)

response = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant and answer question minimal to the point short"},
        {"role": "user", "content": "Hello, I am Joy! Nice to meet you."}
    ]
)

print(response.choices[0].message.content)