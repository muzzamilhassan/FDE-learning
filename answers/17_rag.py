"""
Answers for 17_rag - try the questions first!
"""

import sys

import numpy as np

sys.path.insert(0, "17_rag")   # reuse the lesson's simulated client
import simulated_client

MODEL = simulated_client.MODEL

# Same helpers as the lessons, same names.
STOP_WORDS = {"the", "a", "to", "of", "and", "is"}


def tokenize(text):
    text = text.lower().replace(".", "").replace("?", "")
    return [word for word in text.split() if word not in STOP_WORDS]


def build_vocab(corpus):
    words = sorted({word for doc in corpus for word in tokenize(doc)})
    return {word: index for index, word in enumerate(words)}


def embed(text, vocab):
    vec = np.zeros(len(vocab))
    for word in tokenize(text):
        if word in vocab:
            vec[vocab[word]] = 1.0
    return vec


def cosine_similarity(vec_a, vec_b):
    norm = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)
    if norm == 0:
        return 0.0
    return float(np.dot(vec_a, vec_b) / norm)


# ------------------------------------------------------------------
# embeddings.py
# ------------------------------------------------------------------

# Q1: dot(v, v) / (|v| * |v|) is always 1.0 for a nonzero vector --
#     the length cancels out. No shared words -> dot product 0 ->
#     score 0.0.
ANIMAL_VOCAB = build_vocab(["the dog chases the cat",
                            "the cat chases the mouse"])
animals = embed("the dog chases the cat", ANIMAL_VOCAB)
print("emb Q1 identical:",
      round(cosine_similarity(animals, animals), 6),
      "| disjoint:",
      cosine_similarity(animals, embed("quarterly revenue report",
                                       ANIMAL_VOCAB)))
# -> identical: 1.0 | disjoint: 0.0

# Q2: With no guard, the zero vector's norm is 0 and numpy computes
#     0 / 0 = nan -- no exception, a silent poison. Every comparison
#     with nan is False, so rankings quietly break. The guard
#     returns the honest "nothing known" score: 0.0.
zero = embed("xqzt vvmpl", ANIMAL_VOCAB)      # no known words
print("emb Q2 norm:", np.linalg.norm(zero))
with np.errstate(invalid="ignore"):           # hide numpy's warning
    print("emb Q2 without guard:",
          np.dot(zero, zero) / np.linalg.norm(zero) ** 2)
# -> norm: 0.0 | without guard: nan


# Q3: embed_counts adds 1 per occurrence. Presence-only vectors make
#     "dog dog cat" and "dog cat" IDENTICAL (both just mark dog and
#     cat -> 1.0). Counts see the repetition -> 0.949.
def embed_counts(text, vocab):
    vec = np.zeros(len(vocab))
    for word in tokenize(text):
        if word in vocab:
            vec[vocab[word]] += 1.0
    return vec


DOG_VOCAB = build_vocab(["dog cat"])
binary_double = embed("dog dog cat", DOG_VOCAB)
binary_single = embed("dog cat", DOG_VOCAB)
counts_double = embed_counts("dog dog cat", DOG_VOCAB)
counts_single = embed_counts("dog cat", DOG_VOCAB)
print("emb Q3 binary:", round(cosine_similarity(binary_double,
                                                binary_single), 3),
      "| counts:", round(cosine_similarity(counts_double,
                                           counts_single), 3))
# -> binary: 1.0 | counts: 0.949  (the binary pair scores exactly 1.0)

# ------------------------------------------------------------------
# semantic_search.py
# ------------------------------------------------------------------

# Q1: keyword_search needs the WHOLE query verbatim inside a doc --
#     no FAQ repeats it, so []. search() compares word slots: the
#     query shares "money" and "back" with the refund FAQ, which
#     therefore ranks first.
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
FAQ_VOCAB = build_vocab(FAQ_DOCS)
DOC_MATRIX = np.stack([embed(doc, FAQ_VOCAB) for doc in FAQ_DOCS])


def keyword_search(query, docs):
    return [doc for doc in docs if query.lower() in doc.lower()]


def search(query, k=2):
    query_vec = embed(query, FAQ_VOCAB)
    scores = np.array([cosine_similarity(query_vec, row)
                       for row in DOC_MATRIX])
    best = np.argsort(scores)[::-1][:k]
    return [(float(scores[index]), FAQ_DOCS[index]) for index in best]


query = "how do i get my money back"
top = search(query, k=1)[0]
print("search Q1 keyword:", keyword_search(query, FAQ_DOCS))
print("search Q1 semantic:", round(top[0], 3), top[1][:40] + "...")
# -> keyword: [] | semantic: 0.408 Full refund within 30 days: your...

# Q2: Raw dot products ignore LENGTH. A rambling doc that happens to
#     contain the two query words ties a doc made of exactly them
#     (dot 2 vs 2); cosine divides by the norms, so the focused doc
#     wins.
SMALL_VOCAB = build_vocab(["refund money", "refund money cat ship note"])
small_query = embed("refund money", SMALL_VOCAB)
focused = embed("refund money", SMALL_VOCAB)
rambling = embed("refund money cat ship note", SMALL_VOCAB)
print("search Q2 raw dot:", float(np.dot(small_query, focused)),
      float(np.dot(small_query, rambling)),
      "| cosine:", round(cosine_similarity(small_query, focused), 3),
      round(cosine_similarity(small_query, rambling), 3))
# -> raw dot: 2 2 (tie) | cosine: 1.0 0.632 (focused wins)


# Q3: Wrap search() and drop scores at or below the threshold, so an
#     unrelated query returns [] instead of junk matches.
def only_relevant(query, threshold=0.05, k=2):
    return [(score, doc) for score, doc in search(query, k=k)
            if score > threshold]


print("search Q3 hits:",
      len(only_relevant("how do i get my money back")),
      "| unrelated:", only_relevant("teleporting dragons"))
# -> hits: 1 | unrelated: []

# Q4: All 7 docs, no crash: numpy slices never raise on over-long
#     ranges, so [:99] silently keeps everything there is.
print("search Q4:", len(search("refund", k=99)), "results for k=99")
# -> 7 results for k=99

# ------------------------------------------------------------------
# simple_rag.py
# ------------------------------------------------------------------

# Q1: The answer quotes the refund FAQ and cites it: [1] means
#     "this came from context doc 1", so the user can check the
#     answer is grounded in the documents, not invented.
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

client = simulated_client.SimulatedClient(script=[
    simulated_client.text_response(
        "Full refund within 30 days: your money goes back to the "
        "original payment method. [1]"),
    simulated_client.text_response(
        "I don't know - that is not in my documents."),
    simulated_client.text_response(
        "I don't know - that is not in my documents."),
])

SYSTEM_PROMPT = ("You are the NimbusNote support assistant. Answer "
                 "ONLY from the numbered context. If the answer is "
                 "not there, say you don't know. Cite sources as "
                 "[1], [2].")


def retrieve(question, min_score=0.0):
    query_vec = embed(question, KB_VOCAB)
    scores = np.array([cosine_similarity(query_vec, row)
                       for row in KB_MATRIX])
    best = np.argsort(scores)[::-1][:2]
    contexts = []
    for index in best:
        if scores[index] > min_score:
            contexts.append(KNOWLEDGE_BASE[index])
    return contexts


def build_user_prompt(question, contexts):
    numbered = ""
    for position, doc in enumerate(contexts):
        numbered = numbered + "[" + str(position + 1) + "] " + doc + "\n"
    return "Context:\n" + numbered + "\nQuestion: " + question


def rag_answer(question, min_score=0.0):
    prompt = build_user_prompt(question, retrieve(question, min_score))
    reply = client.create(model=MODEL, max_tokens=300,
                          system=SYSTEM_PROMPT,
                          messages=[{"role": "user", "content": prompt}])
    return reply["content"][0]["text"]


print("rag Q1 ->", rag_answer("How do I get my money back?"))
# -> Full refund within 30 days: your money goes back to the
#    original payment method. [1]


# Q2: With the score check deleted, retrieve still returns the top 2
#     docs -- two unrelated FAQs stuffed into the prompt as
#     "context". A real LLM reads that as permission to blend them
#     into a confident, wrong answer. Keep the filter AND the system
#     line "say you don't know": defense in depth.
def retrieve_no_filter(question):
    query_vec = embed(question, KB_VOCAB)
    scores = np.array([cosine_similarity(query_vec, row)
                       for row in KB_MATRIX])
    best = np.argsort(scores)[::-1][:2]
    return [KNOWLEDGE_BASE[index] for index in best]


print("rag Q2 leaked context:")
print(build_user_prompt("Who is the CEO?",
                        retrieve_no_filter("Who is the CEO?")))
print("rag Q2 stand-in answer:", rag_answer("Who is the CEO?"))
# -> our stand-in still says "I don't know"; a real LLM might not.

# Q3: The best score in this whole KB is about 0.41 (the money-back
#     question). A 0.5 floor drops EVERY doc for EVERY question, so
#     the bot always answers "I don't know". Calibrate thresholds on
#     real scores, never guess them.
question_vec = embed("How do I get my money back?", KB_VOCAB)
scores = [round(cosine_similarity(question_vec, row), 3)
          for row in KB_MATRIX]
print("rag Q3 scores:", scores)
print("rag Q3 with min_score=0.5:",
      rag_answer("How do I get my money back?", min_score=0.5))
# -> all scores below 0.5, so: I don't know - that is not in my
#    documents.

# Q4: SYSTEM carries the standing rules ("ONLY from the context,
#     cite, admit gaps") so they apply to every request; the user
#     message stays pure DATA -- the numbered context and question,
#     rebuilt fresh per question. Mixing rules into data invites
#     both forgetting and prompt injection.

# ------------------------------------------------------------------
# Run: python answers/17_rag.py
# ------------------------------------------------------------------
