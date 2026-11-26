import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)

response = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {"role": "user", "content": "1 dollars in indian rupees right now?"}
    ],
    extra_body={
        # OpenRouter's server-side web search tool
        "tools": [{"type": "openrouter:web_search"}],
        "max_tool_calls": 3,
    },
)

print(response.choices[0].message.content)
