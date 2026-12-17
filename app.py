from flask import Flask, request, jsonify, render_template
from pathlib import Path
import json
import re

app = Flask(__name__)
KB_PATH = Path(__file__).with_name("knowledge_base.json")
STOP_WORDS = {"a", "an", "the", "is", "are", "how", "what", "i", "to", "for", "of", "and", "can", "do", "you"}

def tokenize(text):
    words = re.findall(r"[a-z0-9]+", (text or "").lower())
    return {word for word in words if word not in STOP_WORDS}

def load_knowledge_base():
    with KB_PATH.open(encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list):
        raise ValueError("Knowledge base must be a JSON list.")
    return data

def retrieve_answer(message, entries=None):
    entries = entries if entries is not None else load_knowledge_base()
    query = tokenize(message)
    if not query:
        return {"answer": "Please enter a question so I can search the knowledge base.",
                "matched_question": None, "score": 0.0}
    best_entry, best_score = None, 0.0
    for entry in entries:
        question_tokens = tokenize(entry.get("question", ""))
        answer_tokens = tokenize(entry.get("answer", ""))
        candidate = question_tokens | answer_tokens
        score = len(query & candidate) / len(query | candidate) if (query | candidate) else 0.0
        if score > best_score:
            best_entry, best_score = entry, score
    if best_entry is None or best_score < 0.12:
        return {"answer": "Sorry, I couldn't find a reliable answer in my knowledge base. Try rephrasing your question.",
                "matched_question": None, "score": round(best_score, 3)}
    return {"answer": best_entry["answer"],
            "matched_question": best_entry["question"], "score": round(best_score, 3)}

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/chat")
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    if not message:
        return jsonify(error="Please provide a message."), 400
    return jsonify(retrieve_answer(message))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
