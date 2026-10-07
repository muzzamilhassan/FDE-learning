"""TOPIC: Semantic Search -- Rank Documents by Vector Distance
=====================================================================
SCENARIO
--------
A support bot for the note app "NimbusNote" has 7 FAQ documents. A
user types "how do i get my money back" -- no FAQ contains that
sentence, so exact-phrase search finds nothing. Semantic search
embeds the question and every FAQ, then returns the docs whose
vectors point the same way: the refund policy.

TOPIC
-----
- Pipeline: embed all docs ONCE into a matrix (one row per doc),
  embed the query, score the query against every row, keep top k.
- Keyword search needs the exact wording; vector search needs only
  shared words (a real embedding model needs only shared meaning).
- np.argsort(scores)[::-1][:k] gives the k best doc indices, best
  first.
- Gotcha: raw dot products grow with document length, so long docs
  always win -- cosine divides the length back out.

QUESTIONS
---------
Q1. (predict) Step 2's prints for the money-back query: what does
    keyword_search return, and which FAQ tops the semantic list?
Q2. (bug spot) scores = DOC_MATRIX @ embed(query, VOCAB), then top k
    with argsort. Long FAQs always rank first. What is wrong, and
    what is the one-line fix?
Q3. (write code) Write only_relevant(query, threshold): call
    search(), drop results scoring at or below threshold, so an
    unrelated query returns [].
Q4. (extra) search(query, k=99) with 7 docs -- crash, 99 results, or
    7 results? Say why before you run it.

Run: python 17_rag/semantic_search.py
Answers: answers/17_rag.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------
import numpy as np

STOP_WORDS = {"the", "a", "to", "of", "and", "is"}


def tokenize(text):
    """Toy tokenizer: lowercase, drop . and ?, drop tiny stop words."""
    text = text.lower().replace(".", "").replace("?", "")
    return [word for word in text.split() if word not in STOP_WORDS]


def build_vocab(corpus):
    """One vocabulary slot per unique word across all texts."""
    words = sorted({word for doc in corpus for word in tokenize(doc)})
    return {word: index for index, word in enumerate(words)}


def embed(text, vocab):
    """Text -> vector: 1.0 in the slot of every word the text uses."""
    vec = np.zeros(len(vocab))
    for word in tokenize(text):
        if word in vocab:
            vec[vocab[word]] = 1.0
    return vec


def cosine_similarity(vec_a, vec_b):
    """1.0 = same direction, 0.0 = nothing shared."""
    norm = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)
    if norm == 0:
        return 0.0
    return float(np.dot(vec_a, vec_b) / norm)


# ------------------------------------------------------------------
# Step 1: embed every FAQ once at startup -- queries reuse this.
# ------------------------------------------------------------------
FAQ_DOCS = [
    "Full refund within 30 days: your money goes back to the "
    "original payment method.",
    "We ship to 40 countries. Standard delivery takes 3 to 5 "
    "business days.",
    "Reset your password from the login page: click Forgot Password "
    "and follow the email link.",
    "Offline mode lets you read and edit notes without internet; "
    "changes sync when you reconnect.",
    "The Pro plan costs 9 dollars per month. The free plan includes "
    "100 notes on 1 device.",
    "Delete your account in Settings. All notes are removed "
    "permanently after 30 days.",
    "Nimbus connects to Slack, Google Drive and GitHub on every "
    "plan.",
]

VOCAB = build_vocab(FAQ_DOCS)
DOC_MATRIX = np.stack([embed(doc, VOCAB) for doc in FAQ_DOCS])
print("doc matrix:", DOC_MATRIX.shape, "(docs x vocabulary slots)")


def keyword_search(query, docs):
    """Exact-phrase match: the WHOLE query must appear verbatim."""
    return [doc for doc in docs if query.lower() in doc.lower()]


def search(query, k=2):
    """Embed the query, score vs every doc, return top (score, doc)."""
    query_vec = embed(query, VOCAB)
    scores = np.array([cosine_similarity(query_vec, row)
                       for row in DOC_MATRIX])
    best = np.argsort(scores)[::-1][:k]
    return [(float(scores[index]), FAQ_DOCS[index]) for index in best]


# ------------------------------------------------------------------
# Step 2: same query, two very different searches.
# ------------------------------------------------------------------
query = "how do i get my money back"
print("query       :", query)
print("keyword hits:", keyword_search(query, FAQ_DOCS))
print("semantic top 2:")
for score, doc in search(query, k=2):
    print(f"  {score:.3f}  {doc[:50]}...")
# Substring search needs exact wording; vector search needs shared
# words ("money", "back" are both in the refund FAQ). The 0.000
# second row is an unrelated doc -- simple_rag.py filters those out.

# Step 3: a straight hit, to see the ranking work on another topic.
for score, doc in search("reset my password", k=1):
    print(f"password hit: {score:.3f}  {doc[:50]}...")
