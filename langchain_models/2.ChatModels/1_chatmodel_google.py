from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=1.5
)
response = model.invoke(
    "Answer in plain text only. Do not use Markdown. Write a short poem about the capital of India."
)

print(response.content)