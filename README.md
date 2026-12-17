# Task 4 — Retrieval-Based Chatbot

A lightweight retrieval-based chatbot for answering questions from a small, editable knowledge base. It uses token overlap scoring and returns the best matching prepared answer; it does not generate answers with a large language model.

## Features
- Simple browser chat interface.
- Retrieves answers from `knowledge_base.json`.
- Normalizes text and scores matching entries using token overlap.
- Includes a confidence threshold and a safe fallback response.
- Includes a JSON API at `POST /api/chat`.

## Run
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Visit http://127.0.0.1:5001.

## Customize
Edit `knowledge_base.json` and add entries with `question` and `answer` fields. Restart the app to load the changes.

## API
```json
POST /api/chat
{"message":"How can I contact support?"}
```
Response:
```json
{"answer":"You can contact the support team by email.","matched_question":"How do I contact support?","score":0.5}
```
Scores are simple lexical similarity indicators, not calibrated probabilities. The chatbot only answers from the supplied knowledge base.
