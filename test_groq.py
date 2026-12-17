
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found")

llm = ChatGroq(
    api_key=api_key,
    model="openai/gpt-oss-120b"
)

response = llm.invoke("Write a one-line greeting")

print(response.content)
