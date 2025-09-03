import asyncio
from agents import Runner,set_tracing_disabled
from my_agent.assistant import assistant

set_tracing_disabled(True)

async def main():
    while True:
        # CLI se input lena
        user_input = input("👉 Aapka sawal kya hai?: ")

        if user_input.lower() in ["exit", "quit"]:
            print("🚪 Program band ho gaya.")
            break

        # Agent ko run karna with user input
        result = await Runner.run(assistant, input=user_input)
        print("🤖 Agent ka jawab:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
