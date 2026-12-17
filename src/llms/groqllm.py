from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv(override=True)

    def get_llm(self):
        try:
            os.environ["GROQ_API_KEY"]=self.groq_api_key=os.getenv("GROQ_API_KEY")
            if not self.groq_api_key:
                raise ValueError("Groq API key not found")
            llm=ChatGroq(api_key=self.groq_api_key, model="openai/gpt-oss-120b")
            return llm
        except Exception as e:
            raise ValueError(f"Error occured with exception : {e}")
        