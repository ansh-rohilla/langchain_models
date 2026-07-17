# LangChain Learning Projects

This repository contains small, focused LangChain examples split into two sections:

- `langchain_models/` - examples for LLMs, chat models, embeddings, and document similarity.
- `langchain_prompts/` - examples for prompt templates, chat history, message placeholders, and a Streamlit prompt UI.

## Project Structure

```text
langchain_models/
  1.LLMs/
    1_llm_demo.py
  2.ChatModels/
    1_chatmodel_google.py
    2_chatmodel_hf_api.py
  3.EmbeddedModels/
    1_embedding_google_query.py
    2_embedding_google_docs.py
    3_document_similarity.py
  README.md
  test.py

langchain_prompts/
  chat_prompt_template.py
  chatbot.py
  message_placeholder.py
  messages.py
  prompts_ui.py
  templates.json
  chat_history.txt

requirements.txt
```

## What You Can Learn

- Calling Google Gemini models through LangChain
- Using chat models with system, human, and AI messages
- Creating prompt templates with dynamic variables
- Adding message placeholders for chat history
- Generating query and document embeddings
- Finding similar documents with cosine similarity
- Building a simple Streamlit prompt UI

## Requirements

- Python 3.10 or newer
- Google Gemini API key

## Setup

Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root or inside the folder you are running scripts from:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

## Running Examples

Run model examples:

```bash
python langchain_models/1.LLMs/1_llm_demo.py
python langchain_models/3.EmbeddedModels/3_document_similarity.py
```

Run prompt examples:

```bash
python langchain_prompts/chat_prompt_template.py
python langchain_prompts/message_placeholder.py
```

Run the Streamlit UI:

```bash
streamlit run langchain_prompts/prompts_ui.py
```

## Notes

- `.env` files are ignored so API keys stay local.
- `venv/` is ignored because dependencies can be recreated from `requirements.txt`.
- Some scripts make live model calls and require a valid `GOOGLE_API_KEY`.
