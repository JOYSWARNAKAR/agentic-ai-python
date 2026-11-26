import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel, set_tracing_disabled

# Load environment variables from .env file
load_dotenv()  

# Disable OpenAI tracing (we are using OpenRouter)
set_tracing_disabled(True)

# Connect to OpenRouter
client = AsyncOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)
# Configure the LLM
model = OpenAIChatCompletionsModel(
    model="openrouter/free",
    openai_client=client,
)

# Define the agent
hello_agent = Agent(
    name="Hello World Agent",
    instructions="An agent that greets the user and provides a simple introduction.",
     model=model, 
)

# Run the agent
result = Runner.run_sync(hello_agent, "Hello! I am Joy. in short whats the main difference between llm and agent?")

print(result.final_output)