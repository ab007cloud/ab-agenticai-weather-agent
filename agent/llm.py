import cohere
from dotenv import load_dotenv

load_dotenv()



co = cohere.Client()  # this will automatically read the COHERE_API_KEY from the environment variable

def ask_llm(prompt: str):
    response = co.chat(
        model="command-a-03-2025",
        message=prompt,
        temperature=0
    )
    return response.text