from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Prompt
prompt = PromptTemplate(
    template="Generate 5 interesting facts about {topic}",
    input_variables=["topic"]
)

# Google Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Output Parser
parser = StrOutputParser()

# Create Chain
chain = prompt | model | parser

# Invoke Chain
result = chain.invoke({"topic": "cricket"})

print(result)

# Print Workflow Graph
chain.get_graph().print_ascii()