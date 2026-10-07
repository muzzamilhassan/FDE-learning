"""TOPIC: RAG -- Answering From Your Own Documents
=====================================================================
SCENARIO
--------
The NimbusNote support bot must answer questions from the company's
own FAQs -- not from its imagination. Retrieval-Augmented Generation
(RAG) does that in three steps: retrieve the matching documents,
augment the prompt with them, generate an answer that cites them.

TOPIC
-----
- Three steps: RETRIEVE the matching docs, AUGMENT the prompt with
  them numbered, GENERATE an answer from that prompt.
- system sets the standing rules: answer ONLY from the context,
  cite as [1], [2], and say you don't know when it is not there.
- Gotcha: keep only docs scoring above 0 -- feeding zero-score docs
  to the model hands it unrelated text as "context".
- Chunking: one short doc per vector. Long files get split into
  overlapping chunks first, and each chunk is embedded separately.

QUESTIONS
---------
Q1. (predict) The first demo call: which FAQ does the answer quote,
    and what does the [1] at the end of the answer mean?
Q2. (bug spot) Delete the `if scores[index] > 0` check in
    retrieve(). For "Who is the CEO?", what does the Context section
    hold, and what would a real LLM probably do with it?
Q3. (write code) Add a min_score=0.0 parameter to retrieve() (and
    pass one through rag_answer) that drops docs scoring at or below
    it. Print rag_answer("How do I get my money back?",
    min_score=0.5) -- what comes back, and why?
Q4. (extra) Why does "answer ONLY from the context" belong in the
    system prompt and not in the user message?

Run: python 17_rag/simple_rag.py
Answers: answers/17_rag.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------
import numpy as np

import simulated_client

MODEL = simulated_client.MODEL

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


# One short FAQ per vector keeps each vector on one topic. A 50-page
# PDF embedded whole blends every topic -- split it into overlapping
# chunks (e.g. 500 tokens with 100 overlap) and embed EACH chunk.
KNOWLEDGE_BASE = [
    "Full refund within 30 days: your money goes back to the "
    "original payment method.",
    "Reset your password from the login page: click Forgot Password "
    "and follow the email link.",
    "Offline mode lets you read and edit notes without internet; "
    "changes sync when you reconnect.",
    "The Pro plan costs 9 dollars per month. The free plan includes "
    "100 notes on 1 device.",
    "Standard delivery takes 3 to 5 business days. We ship to 40 "
    "countries.",
]

KB_VOCAB = build_vocab(KNOWLEDGE_BASE)
KB_MATRIX = np.stack([embed(doc, KB_VOCAB) for doc in KNOWLEDGE_BASE])


# ------------------------------------------------------------------
# Step 1: RETRIEVE -- the top 2 docs whose vectors really match.
# ------------------------------------------------------------------
def retrieve(question):
    query_vec = embed(question, KB_VOCAB)
    scores = np.array([cosine_similarity(query_vec, row)
                       for row in KB_MATRIX])
    best = np.argsort(scores)[::-1][:2]
    contexts = []
    for index in best:
        if scores[index] > 0:  # a zero score means "unrelated"
            contexts.append(KNOWLEDGE_BASE[index])
    return contexts


# Step 2: AUGMENT -- glue the numbered docs and the question together.
def build_user_prompt(question, contexts):
    numbered = ""
    for position, doc in enumerate(contexts):
        numbered = numbered + "[" + str(position + 1) + "] " + doc + "\n"
    return "Context:\n" + numbered + "\nQuestion: " + question


SYSTEM_PROMPT = ("You are the NimbusNote support assistant. Answer "
                 "ONLY from the numbered context. If the answer is "
                 "not there, say you don't know. Cite sources as "
                 "[1], [2].")

# Step 3: GENERATE. The script is what a real model would answer for
# each demo question, given the context we just built.
client = simulated_client.SimulatedClient(script=[
    simulated_client.text_response(
        "Full refund within 30 days: your money goes back to the "
        "original payment method. [1]"),
    simulated_client.text_response(
        "I don't know - that is not in my documents."),
])


def rag_answer(question):
    contexts = retrieve(question)
    prompt = build_user_prompt(question, contexts)
    print("--- prompt sent to the model ---")
    print(prompt)
    reply = client.create(model=MODEL, max_tokens=300,
                          system=SYSTEM_PROMPT,
                          messages=[{"role": "user", "content": prompt}])
    return reply["content"][0]["text"]


# PRODUCTION: swap the client for anthropic.Anthropic() and the same
# prompt goes to the real API -- nothing else changes.

print("Q: How do I get my money back?")
print("A:", rag_answer("How do I get my money back?"))
print()
print("Q: Who is the CEO?")
print("A:", rag_answer("Who is the CEO?"))
