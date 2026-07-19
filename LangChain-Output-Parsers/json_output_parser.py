from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# Create Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# Create JSON Output Parser
parser = JsonOutputParser()

# Prompt
prompt = PromptTemplate(
    template="""
Answer the following question.

{format_instructions}

Question: {question}
""",
    input_variables=["question"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

# Create Chain
chain = prompt | model | parser

# Invoke Chain
result = chain.invoke({
    "question": "Tell me about Black Holes."
})

print(result)
print(type(result))