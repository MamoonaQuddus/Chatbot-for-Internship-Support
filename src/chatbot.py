import json
from pathlib import Path
from typing import Tuple

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

BASE_DIR = Path(__file__).resolve().parent.parent

FAQ_FILE = BASE_DIR / "data" / "faqs.json"
TICKET_FILE = BASE_DIR / "data" / "support_tickets.json"

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load data
with open(FAQ_FILE, "r", encoding="utf-8") as f:
    faqs = json.load(f)["faqs"]

with open(TICKET_FILE, "r", encoding="utf-8") as f:
    tickets = json.load(f)["tickets"]

all_questions = []
all_answers = []

for item in faqs:
    all_questions.append(item["question"].lower().strip())
    all_answers.append(item["answer"])

for item in tickets:
    all_questions.append(item["question"].lower().strip())
    all_answers.append(item["answer"])

# Encode questions
question_embeddings = model.encode(all_questions, convert_to_numpy=True)


def answer_question(user_question: str) -> Tuple[str, float]:
    """Answer a user question using semantic search."""
    
    # Encode user question
    user_embedding = model.encode([user_question], convert_to_numpy=True)
    
    # Calculate cosine similarity
    similarities = cosine_similarity(user_embedding, question_embeddings)
    
    best_idx = similarities[0].argmax()
    score = float(similarities[0][best_idx])
    
    # score is already in range [-1, 1], convert to [0, 1]
    normalized_score = (score + 1) / 2
    
    print(f"DEBUG: Best question: {all_questions[best_idx]}")
    print(f"DEBUG: Raw score: {score}")
    print(f"DEBUG: Normalized score: {normalized_score}")
    
    if normalized_score > 0.60:
        return all_answers[best_idx], normalized_score
    else:
        return (
            "I couldn't find a confident answer in our knowledge base. Please contact internship support at support@internship.com for assistance.",
            normalized_score
        )