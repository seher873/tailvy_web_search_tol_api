
#from logging import config
from agents import AsyncOpenAI,OpenAIChatCompletionsModel
from decouple import config
# Load values from .env


api_key = config("GEMINI_API_KEY")  
tavily_api_key = config("TAVILY_API_KEY")
# To install: pip install tavily-python
from tavily import TavilyClient
client = TavilyClient(tavily_api_key)
response = client.search(
    query="example search"
)
base_url = config("BASE_URL")

# Create AsyncOpenAI client with API key
client = AsyncOpenAI(
    api_key=api_key,
    base_url=base_url
)

# Create the model
MODEL = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=client
)
