"""TOPIC: Structured Output (Getting JSON Back)
=====================================================================
SCENARIO
--------
Your catalog app reads product reviews and fills a database: name,
price, category. Free text is useless to a database -- you need JSON
you can parse, check, and retry when the model misbehaves.

TOPIC
-----
- Ask for it plainly: "Respond ONLY with JSON with exactly these
  keys: name, price, category."
- Parse with json.loads, wrapped in try/except json.JSONDecodeError
  -- models love to wrap JSON in prose or markdown fences.
- Validate the keys you need BEFORE using them; a clean parse can
  still hold the wrong keys.
- Gotcha: on failure, retry with a repaired prompt -- 2-3 attempts,
  then give up cleanly (None or a default), never an endless loop.

QUESTIONS
---------
Q1. (predict) json.loads('Here you go: {"a": 1}') -- what happens?
Q2. (bug spot) data = json.loads(text) works, then data["price"]
    crashes. The parse succeeded -- so what is missing?
Q3. (write code) Write extract_product(review_text) -> dict or None:
    ONLY-JSON prompt, safe parse, required-key check.
Q4. (extra) Step 3 appends a repair note to the prompt. Why not just
    resend the identical prompt?

Run: python 16_llm_basics/structured_output.py
Answers: answers/16_llm_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------
import json

import simulated_client

MODEL = simulated_client.MODEL

GOOD_JSON = '{"name": "Aurora Desk Lamp", "price": 42.50, "category": "home"}'
BAD_JSON = ("Sure! Here is the JSON you asked for:\n"
            "```json\n" + GOOD_JSON + "\n```")

review = ("I bought the Aurora Desk Lamp for 42.50 dollars. "
          "Warm light, tiny scratch on the base.")

# The fake model is sloppy until the prompt gets strict, and slips
# once more before the retry in Step 3.
client = simulated_client.SimulatedClient(script=[
    simulated_client.text_response(BAD_JSON),   # vague prompt
    simulated_client.text_response(GOOD_JSON),  # strict prompt
    simulated_client.text_response(BAD_JSON),   # retry attempt 1
    simulated_client.text_response(GOOD_JSON),  # retry attempt 2
])

# ------------------------------------------------------------------
# Step 1: a vague prompt gets JSON wrapped in chatty prose.
# ------------------------------------------------------------------
vague = client.create(model=MODEL, max_tokens=300,
                      messages=[{"role": "user",
                                 "content": "Get the product info: "
                                            + review}])
raw = vague["content"][0]["text"]
print("model said:", raw[:40], "...")
try:
    json.loads(raw)
except json.JSONDecodeError:
    print("json.loads raised: json.JSONDecodeError")

# Step 2: an ONLY-JSON prompt parses -- then check the keys.
strict_prompt = ("Extract the product name, price and category.\n"
                 "Respond ONLY with JSON with exactly these keys: "
                 "name, price, category.\n"
                 "<review>" + review + "</review>")
strict = client.create(model=MODEL, max_tokens=300,
                       messages=[{"role": "user",
                                  "content": strict_prompt}])
data = json.loads(strict["content"][0]["text"])
print("parsed:", data)
print("required keys present:",
      all(key in data for key in ("name", "price", "category")))

# ------------------------------------------------------------------
# Step 3: if parsing fails, retry with a repaired prompt.
# ------------------------------------------------------------------
prompt = strict_prompt
data = None
for attempt in range(1, 4):  # three tries, then give up
    reply = client.create(model=MODEL, max_tokens=300,
                          messages=[{"role": "user", "content": prompt}])
    try:
        data = json.loads(reply["content"][0]["text"])
        break  # parsed -- done
    except json.JSONDecodeError:
        print("attempt", attempt, "was not valid JSON -- retrying")
        prompt = prompt + ("\nYour last output was not valid JSON. "
                           "Respond ONLY with the JSON object itself.")
print("result:", data)
