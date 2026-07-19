from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional
from pydantic import BaseModel, Field, EmailStr


load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

# json schema 
json_schema = {
    "title": "Product Review",
    "type": "object",
    "properties": {
        "summary": {
            "type": "string",       
        "description": "A brief summary of the product review."
        },
        "sentiment": {
            "type": "string",
            "enum": ["positive", "negative", "neutral"],
            "description": "The overall sentiment of the review."
        },
        "key_themes": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "Key themes or topics mentioned in the review."
        },
        "pros": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "List of positive aspects mentioned in the review."
        },
        "cons": {
            "type": "array",
            "items": {
                "type": "string"
            },
            "description": "List of negative aspects mentioned in the review."
        },
        "name": {
            "type": "string",
            "description": "The name of the reviewer."  
        }
    }
}

structured_model = model.with_structured_output(json_schema)

result = structured_model.invoke("""
I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.
The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.
However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.
Pros:
Insanely powerful processor (great for gaming and productivity)
Stunning 200MP camera with incredible zoom capabilities
Long battery life with fast charging
S-Pen support is unique and useful
Cons:
Heavy and large, making one-handed use difficult
Bloatware from Samsung can be annoying
Expensive, with a price tag of $1,300
Overall, the Samsung Galaxy S24 Ultra is a fantastic device for those who want top-tier performance and camera quality, but it comes with a hefty price and some usability trade-offs. If you can handle the size and cost, it’s definitely worth considering for tech enthusiasts and power users.
                                 
Review by Ansh Rohilla
""")

print(result)