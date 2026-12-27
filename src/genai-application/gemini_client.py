from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.interactions.create(
    #model="gemini-3.5-flash-lite",
    model="gemini-3.1-flash-lite",
    input="Explain the importance of fast language models",
)

print(response.output_text)
