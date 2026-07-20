from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnableBranch,
    RunnablePassthrough,
)
from dotenv import load_dotenv

load_dotenv()

# Prompt to generate a detailed report
prompt1 = PromptTemplate(
    template="Write a detailed report on {topic}",
    input_variables=["topic"]
)

# Prompt to summarize the report
prompt2 = PromptTemplate(
    template="Summarize the following text:\n{text}",
    input_variables=["text"]
)

# Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Output Parser
parser = StrOutputParser()

# Report Generation Chain
report_gen_chain = prompt1 | model | parser

# Branch Chain
branch_chain = RunnableBranch(
    (
        lambda x: len(x.split()) > 300,
        prompt2 | model | parser
    ),
    RunnablePassthrough()
)

# Final Chain
final_chain = RunnableSequence(
    report_gen_chain,
    branch_chain
)

# Invoke
result = final_chain.invoke({"topic": "Russia vs Ukraine"})

print(result)