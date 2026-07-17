from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Initial conversation
messages = [
    SystemMessage(content="You are a helpful assistant"),
    HumanMessage(content="Tell me about LangChain")
]

# Send messages to Gemini
result = model.invoke(messages)

# Store Gemini's response
messages.append(AIMessage(content=result.content))

# Print complete conversation
print(messages)