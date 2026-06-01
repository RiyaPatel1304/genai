from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import initialize_agent, AgentType
from dotenv import load_dotenv

import requests
import os

load_dotenv()

# ---------------- WEATHER TOOL ----------------

@tool
def get_weather(city: str) -> str:
    """Get current weather."""

    response = requests.get(
        f"https://wttr.in/{city}?format=j1"
    )

    temp = response.json()['current_condition'][0]['FeelsLikeC']

    return f"{city} temperature is {temp}°C"


# ---------------- LOGIN TOOL ----------------

@tool
def login_user(email: str, password: str) -> str:
    """Login user."""

    url = "https://reqres.in/api/login"

    payload = {
        "email": email,
        "password": password
    }

    response = requests.post(url, json=payload)

    return response.text


# ---------------- LLM ----------------

llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

# ---------------- AGENT ----------------

tools = [get_weather, login_user]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

# ---------------- USER QUERY ----------------

response = agent.invoke(
    "Check weather in Surat"
)

print(response)