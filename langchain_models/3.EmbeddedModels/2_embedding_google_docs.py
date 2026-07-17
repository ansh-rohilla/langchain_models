from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

documents = [
    "Delhi is the capital of India.",
    "Mumbai is the financial capital of India.",
    "Kolkata is famous for its culture.",
    "Chennai is known for its beaches."
]

result = embedding.embed_documents(documents)

print(f"Number of documents: {len(result)}")
print(f"Embedding dimension: {len(result[0])}")
print(result[0][:10])  # First 10 values of the first embedding