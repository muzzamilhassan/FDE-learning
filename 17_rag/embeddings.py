"""TOPIC: Embeddings -- Turning Text Into Vectors
=====================================================================
SCENARIO
--------
You are building an app that answers questions over company
documents. A user asks "how do I get my money back", but no document
contains that exact phrase. Embeddings fix this: text becomes a
vector of numbers, and nearby vectors mean related texts.

TOPIC
-----
- An embedding maps text -> a fixed-length vector of numbers. You
  compare vectors, not strings.
- Toy version: one vocabulary slot per unique word; a text's vector
  marks each word it uses with a 1.
- Cosine similarity dot(a, b) / (|a| * |b|): 1.0 = same direction,
  0.0 = nothing shared.
- Gotcha: text with no known words is the zero vector, and dividing
  by its norm (0) gives nan -- so guard it.

QUESTIONS
---------
Q1. (predict) cosine_similarity(animals, animals) and
    cosine_similarity(animals, finance) from Step 2 -- two numbers?
Q2. (bug spot) A teammate deletes the `if norm == 0` guard, then
    embeds "xqzt vvmpl" (no known words). What comes back, and why
    is that dangerous in a ranking?
Q3. (write code) Write embed_counts(text, vocab) that adds 1 per
    occurrence instead of marking a 1. Compare cosine_similarity of
    embed("dog dog cat") vs embed("dog cat"), then the same pair
    with embed_counts. Which pair scores exactly 1.0?

Run: python 17_rag/embeddings.py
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
        if word in vocab:  # unseen words are skipped, not an error
            vec[vocab[word]] = 1.0
    return vec


def cosine_similarity(vec_a, vec_b):
    """1.0 = same direction, 0.0 = nothing shared."""
    norm = np.linalg.norm(vec_a) * np.linalg.norm(vec_b)
    if norm == 0:  # zero vector: nothing known, score 0
        return 0.0
    return float(np.dot(vec_a, vec_b) / norm)


# PRODUCTION: a real app swaps embed() for a trained embedding-model
# call. That model matches MEANING -- everything downstream stays.

# ------------------------------------------------------------------
# Step 1: a small corpus becomes a vocabulary of numbered slots.
# ------------------------------------------------------------------
corpus = [
    "the dog chases the cat",
    "the cat chases the mouse",
    "the quarterly revenue report grew",
]
vocab = build_vocab(corpus)
print("vocabulary:", list(vocab))

# Step 2: embed each text, then compare with cosine similarity.
animals = embed("the dog chases the cat", vocab)
other_animals = embed("the cat chases the mouse", vocab)
finance = embed("the quarterly revenue report grew", vocab)

print("animals vs other animals:",
      round(cosine_similarity(animals, other_animals), 3))
print("animals vs finance      :",
      round(cosine_similarity(animals, finance), 3))
# 0.667 vs 0.0: the animal sentences share 2 of their 3 words,
# finance shares nothing.

# Step 3: the gotcha -- no known words means the zero vector.
puppy = embed("a puppy runs after a kitten", vocab)
print("puppy sentence vs animals:",
      cosine_similarity(puppy, animals))
# 0.0, not nan: the guard in cosine_similarity catches it. A trained
# model would score this sentence HIGH -- puppy really is a dog.
