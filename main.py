from langchain.agents import create_agent
from dotenv import load_dotenv
import os
load_dotenv()

def get_weather(city: str) -> str:
    """Get weather from given city."""
    return f"It's always sunny in {city}!"

def main():
    print("Hello from learninglangchain!")
    os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
    agent = create_agent(
        model="gpt-5",
        tools=[get_weather],
        system_prompt="You are a helpful assistant"
    )

    response = agent.invoke(
        {"messages": [{"role": "user", "content": "what is the weather in New Delhi"}]}
    )

    print(response)

if __name__ == "__main__":
    main()
