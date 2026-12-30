# Chat With Your Study Notes

A RAG app that answers questions from your PDF notes with page
numbers and creates quizzes from them.

## Features
- Upload a PDF
- Ask questions and get answers with page references
- Generate multiple choice quizzes
- Handles the API rate limit by waiting and retrying

## Tech stack
Python, FastAPI, Streamlit, Gemini API, LangChain text splitters,
PostgreSQL with pgvector (Neon)

## How it works
1. Text is extracted page by page and split into chunks
2. Each chunk is turned into an embedding and stored
3. The closest chunks to a question are retrieved
4. Gemini answers using those chunks

## Run it locally
1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your keys
3. `uvicorn app.main:app --reload`
4. In a second terminal: `streamlit run frontend/streamlit_app.py`

## Limitations
- Scanned PDFs are not supported
- AI answers can be wrong, so check the page
- No user login yet


**Live demo:** https://study-notes-chat-j2omn4tfsowz5nxaem487y.streamlit.app/
