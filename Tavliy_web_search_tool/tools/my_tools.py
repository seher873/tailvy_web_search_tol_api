

from decouple import config
from agents import function_tool
import requests
from tavily import TavilyClient

tavily_api_key = config("TAVILY_API_KEY")
tavily_client = TavilyClient(tavily_api_key)

@function_tool
def tavily_web_search_tool(query:str)->str:
    """This is tavily web search tool"""
    print("tavily tool fire...")
    response = tavily_client.search(query)
    return response

