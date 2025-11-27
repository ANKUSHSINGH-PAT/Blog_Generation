from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

class GroqLLM:
    def __init__(self):
        self.groq_api_key = os.getenv("GROQ_API_KEY")

        if not self.groq_api_key:
            raise ValueError("❌ GROQ_API_KEY not found in .env")

    def get_llm(self):
        try:
            llm = ChatGroq(
                model="llama-3.1-8b-instant",
                groq_api_key=self.groq_api_key
            )
            return llm

        except Exception as e:
            print(f"❌ Error initializing Groq LLM: {e}")
            return None
