# RAG Project

Starter folder for a retrieval-augmented generation project.

## Structure

- `data/documents/` — source documents
- `data/index/` — generated retrieval index
- `docs/` — project documentation
- `notebooks/` — experiments and analysis
- `src/` — application source code
- `tests/` — automated tests

## Run the application

Add PDF files to `data/documents/` and set `OPENAI_API_KEY` in your environment
or a `.env` file. Then run from the project directory:

```bash
uv sync
uv run python -m src.retriever.retriever
```

The application loads the PDFs, creates embeddings, and adds them to Chroma
each time it runs before asking for a question.

The chat router retrieves from an existing Chroma collection; run the
application first to create it. The router does not re-ingest PDFs on import.

To start the API from the project directory:

```bash
uv run uvicorn src.api.api:app --reload
```

Send a `POST` request to `http://127.0.0.1:8000/ask` with a JSON body such as
`{"question": "Your question"}`. Interactive documentation is at
`http://127.0.0.1:8000/docs`.
