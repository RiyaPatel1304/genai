from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.tools import tool
import requests
import os

load_dotenv()

@tool
def get_weather(city: str):
    """Return current weather of a city."""

    response = requests.get(f"https://wttr.in/{city}?format=j1")

    return response.json()['current_condition'][0]["FeelsLikeC"]

client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

client_with_tools = client.bind_tools([get_weather])

response = client_with_tools.invoke(
    "what is the weather in Ahmedabad?"
)

print(response.tool_calls)

if response.tool_calls:

    tool_call = response.tool_calls[0]

    tool_name = tool_call["name"]

    tool_args = tool_call["args"]

    if tool_name == "get_weather":

        result = get_weather.invoke(tool_args)

        print("Weather:", result, "°C")

else:
    print(response.content)