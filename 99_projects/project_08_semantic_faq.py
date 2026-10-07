"""
=====================================================================
PROJECT: Semantic FAQ Search + RAG Answer  (Difficulty: advanced)
=====================================================================
SCENARIO
--------
NimbusNote is a fictional note-taking app whose support inbox drowns
in the same eight questions. You build a tiny "ask the docs" feature:
turn the FAQ articles into vectors, rank them against a user question
with cosine similarity, and hand the best matches to an answer
builder. No API key needed -- the embedding and the LLM are simulated.

WHAT YOU WILL PRACTICE
----------------------
- Text -> vectors: bag-of-words counts with numpy
- Cosine similarity: dot products and norms
- Top-k retrieval: the "R" in RAG
- Building the exact prompt a real LLM would receive

YOUR TASKS
----------
1. Write build_vectorizer(docs): the vocabulary {word: column} and a
   count matrix with one row per document (tokenize is given).
2. Write cosine_similarity(), vectorize_query() and search(): score
   every document and return the top k best matches.
3. Write build_prompt() and compose_answer(): assemble the exact
   prompt a real LLM would get, then the simulated answer from the
   top document.
(Optional stretch: print all 8 similarity scores for one query.)

STARTER CODE
------------
Run with: python 99_projects/project_08_semantic_faq.py
A full solution is in answers/projects/.
=====================================================================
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
    """Given: lowercase, keep runs of letters/digits, drop punctuation.
    "Prices? PRO $5!" -> ["prices", "pro", "5"]"""
    return re.findall(r"[a-z0-9]+", text.lower())


def build_vectorizer(docs: list[dict[str, str]]) -> tuple[dict[str, int], np.ndarray]:
    """TODO 1: collect every token into ONE sorted set -> vocab = {word:
    column}; then a np.zeros matrix with one row per doc, +1 per token."""
    print("TODO: implement build_vectorizer()")
    return {}, np.zeros((0, 0))


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """TODO 2: dot(a, b) / (norm(a) * norm(b)); 0.0 when either is
    all zeros (otherwise you divide by zero)."""
    print("TODO: implement cosine_similarity()")
    return 0.0


def vectorize_query(query: str, vocab: dict[str, int]) -> np.ndarray:
    """TODO 2: a zeros vector of len(vocab), +1 for each query token
    that is in the vocab. Unknown words are simply ignored."""
    print("TODO: implement vectorize_query()")
    return np.zeros(len(vocab))


def search(query: str, docs: list[dict], vocab: dict[str, int],
           matrix: np.ndarray, k: int = 2) -> list[tuple[float, dict]]:
    """TODO 2: score every doc against the query vector, sort best
    first, return the top k as (score, doc) pairs."""
    print("TODO: implement search()")
    return []


def build_prompt(query: str, results: list[tuple[float, dict]]) -> str:
    """TODO 3: return ONE string a real LLM would receive:
    instructions, then numbered context blocks, then the question."""
    print("TODO: implement build_prompt()")
    return ""


def compose_answer(query: str, results: list[tuple[float, dict]]) -> str:
    """TODO 3: the SIMULATED LLM -- a short answer from the top doc,
    prefixed with "[SIMULATED LLM]".

    IN REAL LIFE (module 16) this body is one API call:
        response = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=1024,
            messages=[{"role": "user",
                       "content": build_prompt(query, results)}],
        )
    """
    print("TODO: implement compose_answer()")
    return ""


def main() -> None:
    print("=" * 58)
    print("  SEMANTIC FAQ SEARCH + RAG ANSWER -- starter")
    print("  Retrieve the right docs, then answer from them.")
    print("=" * 58)

    vocab, matrix = build_vectorizer(FAQ_DOCS)
    if matrix.size == 0:
        print("\n  The knowledge base is not embedded yet --")
        print("  implement tasks 1-3 to bring the search to life.")
        return

    for number, query in enumerate(DEMO_QUERIES, start=1):
        print(f"\nQuery {number}: {query}")
        results = search(query, FAQ_DOCS, vocab, matrix, k=2)
        for score, doc in results:
            print(f"  {score:.3f}  {doc['id']}  ({doc['title']})")
        if number == 1:
            print("\n  --- the prompt that would go to the real LLM ---")
            print(indent(build_prompt(query, results), "  "))
        print("\n  " + compose_answer(query, results).replace("\n", "\n  "))

    print("\nThat is RAG: retrieve first, answer only from what you retrieved.")


if __name__ == "__main__":
    main()
