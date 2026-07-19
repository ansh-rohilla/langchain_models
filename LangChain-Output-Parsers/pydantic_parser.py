from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()

# Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# Schema
class Person(BaseModel):
    name: str = Field(description="Name of the person")
    age: int = Field(gt=18, description="Age of the person")
    city: str = Field(description="City of the person")

# Parser
parser = PydanticOutputParser(pydantic_object=Person)

# Prompt
prompt = PromptTemplate(
    template="""
Generate the name, age and city of a fictional {place} person.

{format_instructions}
""",
    input_variables=["place"],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    }
)

# Chain
chain = prompt | model | parser

# Invoke
result = chain.invoke({
    "place": "Sri Lankan"
})

print(result)
print(type(result))