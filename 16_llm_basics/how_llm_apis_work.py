"""TOPIC: How LLM APIs Work
=====================================================================
SCENARIO
--------
You are adding an AI feature to a support-desk app: someone types a
ticket, your code calls a model, a suggested reply comes back. This
lesson shows the anatomy of that call, and why a multi-turn
"conversation" is just the same call made over and over.

TOPIC
-----
- client.create(model, max_tokens, messages) sends the chat; the
  reply is a plain dict holding stop_reason and content.
- messages is a list of {"role": ..., "content": ...} dicts; system
  is a separate string of standing instructions, not a message.
- content is a LIST of blocks; the words live in the text block.
- Gotcha: the API is stateless -- it remembers nothing between
  calls, so every turn you resend the WHOLE list. Drop a turn and
  the model forgets it.

QUESTIONS
---------
Q1. (predict) Step 3 prints three lines. What does each show, and
    why do the last two differ?
Q2. (bug spot) client.create(model=MODEL, messages=[...]) -- no
    max_tokens. What happens, and why is that argument required?
Q3. (write code) Write chat(user_text): append to one history list,
    call create() with the WHOLE list, append the reply, return it.
Q4. (extra) Step 4's reply is cut off. What is stop_reason, and what
    is the fix?

Run: python 16_llm_basics/how_llm_apis_work.py
Answers: answers/16_llm_basics.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------
import simulated_client

MODEL = simulated_client.MODEL

# ------------------------------------------------------------------
# Step 1: one call in, one reply dict out. This dict IS the response.
# ------------------------------------------------------------------
client = simulated_client.SimulatedClient(script=[
    simulated_client.text_response("Try a 10-second power reset first."),
])

response = client.create(
    model=MODEL,
    max_tokens=300,  # required: caps the reply length
    system="You are a concise support assistant.",
    messages=[{"role": "user", "content": "My laptop will not boot."}])
print(response)
# {"stop_reason": "end_turn", "content": [{"type": "text", "text": ...}]}

# Step 2: the words live in the first content block.
print("stop_reason:", response["stop_reason"])
print("text       :", response["content"][0]["text"])

# ------------------------------------------------------------------
# Step 3: stateless API -- the reply depends only on the messages
# list you send THIS call, so a chat means resending the whole list.
# ------------------------------------------------------------------
client = simulated_client.SimulatedClient(script=[
    simulated_client.text_response("Nice to meet you, Sam!"),
    simulated_client.text_response("I don't know your name."),
    simulated_client.text_response("Your name is Sam."),
])

history = [{"role": "user", "content": "Hi! My name is Sam."}]
turn_1 = client.create(model=MODEL, max_tokens=300, messages=history)
print("turn 1          :", turn_1["content"][0]["text"])

# History dropped: this call's list never saw the name.
dropped = client.create(model=MODEL, max_tokens=300, messages=[
    {"role": "user", "content": "What is my name?"}])
print("turn 2, dropped :", dropped["content"][0]["text"])

# Whole history resent: the name is back in the list.
history.append({"role": "assistant",
                "content": turn_1["content"][0]["text"]})
history.append({"role": "user", "content": "What is my name?"})
resent = client.create(model=MODEL, max_tokens=300, messages=history)
print("turn 2, resent  :", resent["content"][0]["text"])

# ------------------------------------------------------------------
# Step 4: stop_reason flags a reply that was cut off by max_tokens.
# ------------------------------------------------------------------
client = simulated_client.SimulatedClient(script=[
    simulated_client.text_response("Refunds are accepted within 30",
                                   stop_reason="max_tokens"),
])
cut = client.create(model=MODEL, max_tokens=8,  # much too small
                    messages=[{"role": "user",
                               "content": "What is the refund window?"}])
print(cut["stop_reason"], "-", cut["content"][0]["text"])
