from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# Create Gemini LLM
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# Output Parser
parser = StrOutputParser()

# Prompt 1: Generate detailed report
report_prompt = PromptTemplate(
    template="Write a detailed report on {topic}.",
    input_variables=["topic"]
)

# Prompt 2: Summarize report
summary_prompt = PromptTemplate(
    template="""Write a summary of the following text in exactly 5 lines.

{text}
""",
    input_variables=["text"]
)

# Create chains
report_chain = report_prompt | model | parser
summary_chain = summary_prompt | model | parser

# Step 1: Generate report
report = report_chain.invoke({"topic": "Black Hole"})

print("Detailed Report:\n")
print(report)

# Step 2: Generate summary
summary = summary_chain.invoke({"text": report})

print("\nSummary:\n")
print(summary)