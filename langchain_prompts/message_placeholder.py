from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

# Initialize Gemini
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Chat Template
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful customer support agent"),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{query}")
])

# Chat history
chat_history = [
    HumanMessage(content="Hi"),
    AIMessage(content="Hello! How can I help you today?"),
    HumanMessage(content="I haven't received my order."),
    AIMessage(content="I'm sorry to hear that. Could you provide your order ID?")
]

# Create chain
chain = chat_template | model

# Invoke
result = chain.invoke({
    "chat_history": chat_history,
    "query": "Where is my refund?"
})

print(result.content)