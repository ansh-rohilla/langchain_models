from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import (
    RunnableSequence,
    RunnableParallel,
    RunnablePassthrough,
)
from dotenv import load_dotenv

load_dotenv()

# Prompt to generate a joke
prompt1 = PromptTemplate(
    template="Write a joke about {topic}",
    input_variables=["topic"]
)

# Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# Output Parser
parser = StrOutputParser()

# Prompt to explain the joke
prompt2 = PromptTemplate(
    template="Explain the following joke:\n{text}",
    input_variables=["text"]
)

# Joke Generation Chain
joke_gen_chain = RunnableSequence(
    prompt1,
    model,
    parser
)

# Parallel Chain
parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation": RunnableSequence(
        prompt2,
        model,
        parser
    )
})

# Final Chain
final_chain = RunnableSequence(
    joke_gen_chain,
    parallel_chain
)

# Invoke
result = final_chain.invoke({"topic": "cricket"})

print("Joke:\n")
print(result["joke"])

print("\nExplanation:\n")
print(result["explanation"])