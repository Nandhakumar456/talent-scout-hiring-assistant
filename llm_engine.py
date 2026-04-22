import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# We point the standard OpenAI client to the free Groq servers
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ.get("OPENAI_API_KEY")
)

def get_llm_response(messages):
    """Sends the conversation history to the LLM and returns the response."""
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant", # Using Groq's blazing fast Llama 3 model
            messages=messages,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error connecting to LLM: {str(e)}"