# LangChain Models

Small, focused Python examples for learning how to use LangChain with Google Gemini models, chat models, and embedding-based document similarity.

## What Is Inside

This repository is organized as a set of runnable learning scripts:

```text
1.LLMs/
  1_llm_demo.py                 Basic Google Gemini LLM invocation

2.ChatModels/
  1_chatmodel_google.py         Google Gemini chat model example
  2_chatmodel_hf_api.py         Chat model example using LangChain's chat interface

3.EmbeddedModels/
  1_embedding_google_query.py   Generate an embedding for a single query
  2_embedding_google_docs.py    Generate embeddings for multiple documents
  3_document_similarity.py      Find the most relevant document with cosine similarity

test.py                         Print the installed LangChain version
requirements.txt                Project dependencies
```

## Features

- Google Gemini LLM calls through LangChain
- Chat model examples with `ChatGoogleGenerativeAI`
- Google embedding examples with `GoogleGenerativeAIEmbeddings`
- Document similarity search using embeddings and cosine similarity
- Environment variable loading with `python-dotenv`

## Requirements

- Python 3.10 or newer
- A Google API key for Gemini

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

## Running Examples

Run any script directly with Python:

```bash
python 1.LLMs/1_llm_demo.py
python 2.ChatModels/1_chatmodel_google.py
python 3.EmbeddedModels/3_document_similarity.py
```

## Document Similarity Example

The document similarity script:

1. Creates embeddings for a small set of cricket-related documents.
2. Creates an embedding for a user query.
3. Compares the query against the documents with cosine similarity.
4. Prints the most relevant document and similarity score.

Example query:

```text
who has finishing skills?
```

The expected match is the document about MS Dhoni.

## Notes

- Do not commit your `.env` file or API keys.
- The local `venv` folder is intentionally ignored because dependencies can be restored from `requirements.txt`.
- Some examples make live API calls and require a valid `GOOGLE_API_KEY`.
