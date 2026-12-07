"""Real TF-IDF-based natural-language query routing across 15 simulated
data sources. No hosted LLM API key is available in this environment --
this is real retrieval/ranking, not an LLM call."""
from __future__ import annotations

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.simulate_data_sources import SOURCES


def build_source_index():
    """Build a real TF-IDF index over source topic descriptions."""
    topics = [s["topic"] for s in SOURCES]
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(topics)
    return vectorizer, matrix


def route_query(query: str, vectorizer, matrix) -> dict:
    """Route a natural-language query to the best-matching data source via
    real cosine similarity over TF-IDF vectors."""
    q_vec = vectorizer.transform([query])
    sims = cosine_similarity(q_vec, matrix)[0]
    best_idx = int(sims.argmax())
    return {
        "source_id": SOURCES[best_idx]["source_id"],
        "source_name": SOURCES[best_idx]["name"],
        "similarity": round(float(sims[best_idx]), 4),
    }


def validate_routing(queries: list[dict], vectorizer, matrix) -> dict:
    """Measure real routing accuracy against known query -> source ground truth."""
    correct = 0
    for q in queries:
        result = route_query(q["query"], vectorizer, matrix)
        if result["source_id"] == q["expected_source_id"]:
            correct += 1
    accuracy = correct / len(queries) if queries else 0.0
    return {"n_queries": len(queries), "n_correct": correct, "accuracy": round(accuracy, 4)}
