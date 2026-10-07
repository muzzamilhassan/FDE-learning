"""
Solution for Project 08 - Semantic FAQ Search + RAG Answer.

Same functions and demo as the starter in 99_projects/, fully
implemented. 100% offline and keyless: the LLM call exists only as
the commented shape in compose_answer(). Run it with:
    python answers/projects/project_08_semantic_faq_solution.py
"""

from __future__ import annotations

import re
from textwrap import indent

import numpy as np

FAQ_DOCS: list[dict[str, str]] = [
    {"id": "faq_offline", "title": "Offline access",
     "text": "NimbusNote works fully offline. Notes you open are cached on "
             "your device and sync automatically the next time you connect."},
    {"id": "faq_pricing", "title": "Pricing",
     "text": "The free plan includes 3 notebooks and 1000 notes. The Pro plan "
             "costs 5 dollars per month and unlocks unlimited notebooks and "
             "version history."},
    {"id": "faq_sharing", "title": "Sharing and collaboration",
     "text": "Share any notebook by entering a teammate's email. People with "
             "a read only link can view your notes but never edit them."},
    {"id": "faq_export", "title": "Export and backup",
     "text": "Export everything at once from Settings, then choose Markdown, "
             "PDF or HTML. Backups download as a single zip file."},
    {"id": "faq_security", "title": "Security",
     "text": "All notes are encrypted with AES 256 both in transit and at "
             "rest. Two factor authentication is available on every plan."},
    {"id": "faq_mobile", "title": "Mobile apps",
     "text": "NimbusNote has apps for iOS and Android. Scans of handwritten "
             "pages become searchable text through on device OCR."},
    {"id": "faq_search", "title": "Search",
     "text": "Search covers every notebook and quotes give exact phrase "
             "matches. Search also looks inside attached PDF files."},
    {"id": "faq_refund", "title": "Cancellation and refunds",
     "text": "You can cancel your subscription any time from Settings. "
             "Yearly plans come with a 30 day money back guarantee, no "
             "questions asked."},
]

DEMO_QUERIES = [
    "Can I use NimbusNote offline on a plane?",
    "How much does the paid plan cost?",
    "Is my data encrypted, and can I get my money back?",
]


def tokenize(text: str) -> list[str]:
    """Given: lowercase, keep runs of letters/digits, drop punctuation."""
    return re.findall(r"[a-z0-9]+", text.lower())


def build_vectorizer(docs: list[dict[str, str]]) -> tuple[dict[str, int], np.ndarray]:
    """The vocabulary + one count row per document.

    Sorted set -> deterministic column order, so the vectors come out
    identical on every machine.
    """
    words = sorted({token for doc in docs for token in tokenize(doc["text"])})
    vocab = {word: column for column, word in enumerate(words)}
    matrix = np.zeros((len(docs), len(vocab)), dtype=float)
    for row, doc in enumerate(docs):
        for token in tokenize(doc["text"]):
            matrix[row, vocab[token]] += 1.0
    return vocab, matrix


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """The angle between two vectors, as a 0..1 overlap score here."""
    denominator = np.linalg.norm(a) * np.linalg.norm(b)
    if denominator == 0.0:
        return 0.0
    return float(np.dot(a, b) / denominator)


def vectorize_query(query: str, vocab: dict[str, int]) -> np.ndarray:
    """The query in the SAME vector space as the documents."""
    vector = np.zeros(len(vocab), dtype=float)
    for token in tokenize(query):
        if token in vocab:
            vector[vocab[token]] += 1.0
    return vector


def search(query: str, docs: list[dict], vocab: dict[str, int],
           matrix: np.ndarray, k: int = 2) -> list[tuple[float, dict]]:
    """Score every doc, sort best first, keep the top k."""
    query_vec = vectorize_query(query, vocab)
    scored = [(cosine_similarity(query_vec, matrix[row]), doc)
              for row, doc in enumerate(docs)]
    scored.sort(key=lambda pair: pair[0], reverse=True)
    return scored[:k]


def build_prompt(query: str, results: list[tuple[float, dict]]) -> str:
    """The exact string a real LLM would receive.

    Everything the model "knows" lives in this string: instructions
    first, then numbered context, then the question.
    """
    blocks = [f"[{position}] ({doc['id']}) {doc['text']}"
              for position, (_, doc) in enumerate(results, start=1)]
    context = "\n".join(blocks) if blocks else "(nothing retrieved)"
    return (
        "You are the NimbusNote support assistant.\n"
        "Answer the user's question using ONLY the context below.\n"
        "If the context does not answer it, say you will escalate "
        "to a human colleague.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n"
        "Answer:"
    )


def compose_answer(query: str, results: list[tuple[float, dict]]) -> str:
    """The SIMULATED LLM: title + first sentence of the top doc, plus
    the runner-up as related reading. (The real call is in the starter.)"""
    if not results or results[0][0] == 0.0:
        return ("[SIMULATED LLM] I could not find a matching FAQ article -- "
                "escalating this to a human colleague.")
    best_score, best_doc = results[0]
    first_sentence = best_doc["text"].split(". ")[0].rstrip(".") + "."
    lines = [f"[SIMULATED LLM] From the '{best_doc['title']}' article:",
             f"  {first_sentence}"]
    if len(results) > 1 and results[1][0] > 0.0:
        lines.append(f"  Related reading: '{results[1][1]['title']}'.")
    return "\n".join(lines)


def main() -> None:
    print("=" * 58)
    print("  SEMANTIC FAQ SEARCH + RAG ANSWER -- solution")
    print("=" * 58)

    vocab, matrix = build_vectorizer(FAQ_DOCS)
    print(f"  knowledge base: {len(FAQ_DOCS)} docs, "
          f"{len(vocab)} unique words -> matrix {matrix.shape}")

    for number, query in enumerate(DEMO_QUERIES, start=1):
        print(f"\nQuery {number}: {query}")
        results = search(query, FAQ_DOCS, vocab, matrix, k=2)
        print("  retrieved (cosine similarity):")
        for score, doc in results:
            print(f"    {score:.3f}  {doc['id']:<14} ({doc['title']})")
        if number == 1:
            print("\n  --- the prompt that would go to the real LLM ---")
            print(indent(build_prompt(query, results), "  "))
        print("\n  " + compose_answer(query, results).replace("\n", "\n  "))

    print("\nThat is RAG: retrieve first, answer only from what you retrieved.")


if __name__ == "__main__":
    main()
