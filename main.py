from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os

load_dotenv()


def main():
    print("Hello, LangChain!")
    #print("Using Google Gemini API Key:", os.getenv("GEMINI_API_KEY"))
    #llm = ChatGoogleGenerativeAI(
    #model="gemini-3.5-flash-lite",
    #google_api_key=os.getenv("GEMINI_API_KEY")
    #)
    #response = llm.invoke("Hello?").content
    #print(response[0]["text"])

    # Create a simple prompt template
    template = "You are a course instructor. Create a short {topic} lesson for beginners."
    prompt = PromptTemplate(
    input_variables=["topic"],  # Variables to be replaced
    template=template
    )

    # Format the prompt with actual values
    formatted_prompt = prompt.format(topic="Python programming")
    print("Formatted Prompt:\n", formatted_prompt)

if __name__ == "__main__":
    main()