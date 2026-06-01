from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize OpenAI model
client = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)

# Prompt template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        ("user", "What is the current weather in {city}?")
    ]
)

# Create chain
chain = prompt | client

# User input
city = input("Enter city name: ")

# Invoke chain
response = chain.invoke({
    "city": city
})

# Print response
print("\nAI Response:")
print(response.content)