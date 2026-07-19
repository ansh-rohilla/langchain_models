from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Create Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# Define Output Schema
class BlackHole(BaseModel):
    title: str = Field(description="Title of the topic")
    summary: str = Field(description="A short summary of the topic")
    facts: list[str] = Field(description="A list of 5 important facts")

# Create Structured Model
structured_model = model.with_structured_output(BlackHole)

# Invoke Model
result = structured_model.invoke(
    "Tell me about Sun."
)

# print(result)
# print(type(result))

# Access individual fields
print("Title : ", result.title)
print("Summary : ", result.summary)
print("Facts : ", result.facts)