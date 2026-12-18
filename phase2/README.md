# CareerMate AI – Phase 2

A local, offline knowledge-based chatbot for engineering students. The chatbot uses a compact first-order-logic knowledge base and deterministic inference algorithms; it does not call external AI APIs.

## Run on Windows

1. Install Python 3.10 or later.
2. Extract this ZIP.
3. Open the extracted `CareerMate_AI_Phase2` folder.
4. Run `start.bat`, or execute:

```bash
python -m pip install -r requirements.txt
python -m uvicorn backend.app:app --reload --port 8000
```

5. Open <http://127.0.0.1:8000>.

## Knowledge-base answers

For a recognized topic such as `Java`, `Explain inheritance`, `Explain DSA`, `Explain string`, or `Explain interview preparation`, the chat response displays only two sections: **Facts** and **Rules**. It does not add a textbook explanation, code example, expected output, proof-tree narrative, intent footer, or proof-status footer.

The compact knowledge base contains **43 facts and 12 parameterized Horn rules**. Facts and rules are also visible on the Knowledge Base page. The Logical Reasoning page and `/api/reason` endpoint remain available for demonstrations of forward chaining, backward chaining, and Horn-clause SLD resolution.

## Tests

```bash
python -m unittest discover -s tests -v
```

## Local endpoints

- `GET /api/health`
- `POST /api/chat`
- `GET /api/knowledge-base`
- `GET /api/topics`
- `POST /api/reason`
- `POST /api/clear-context`

The application has no external runtime API dependency. Package installation may require internet access if dependencies are not already installed.
