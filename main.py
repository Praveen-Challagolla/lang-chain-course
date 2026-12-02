from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()


def main():
    print("Hello, LangChain!")
    llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY")
    )
    response = llm.invoke("Hello?").content
    print(response[0]["text"])
    

if __name__ == "__main__":
    main()