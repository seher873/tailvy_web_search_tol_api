from agents import Agent
from tools.my_tools import tavily_web_search_tool
from config.my_config import MODEL
from tools.my_tools import  tavily_web_search_tool

assistant = Agent(
    name="My Assistant",
    instructions="Tum ek helpful assistant ho. Agar user weather pooche to get_weather tool use karo.",
    tools=[tavily_web_search_tool],
    model=MODEL
)
