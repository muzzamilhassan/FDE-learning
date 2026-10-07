"""TOPIC: The Agent Loop -- LLM + Tools + a While Loop
=====================================================================
SCENARIO
--------
One tool call answered the weather question. But "How many words are
in the Paris weather report, and what is 17 * 23?" needs a chain:
fetch the report, count its words, multiply. An agent is just a loop
that feeds tool results back until the model answers in plain text.

TOPIC
-----
- The loop: create() -> stop_reason "tool_use"? Run the tool, append
  the tool_result, call again. Plain text? The model is done.
- The messages list carries everything, so the model re-reads its
  own tool calls and your results on every turn.
- max_steps is the guard rail -- a stuck model must not loop
  forever.
- Gotcha: a tool error is an OBSERVATION. Send it back with
  is_error; never let an exception kill the whole loop.

QUESTIONS
---------
Q1. (predict) The demo runs the goal twice. How many tool calls
    before the final text answer, and in what order? And what does
    the max_steps=2 run print instead?
Q2. (bug spot) Inside the loop someone calls the tool bare:
    FUNCTIONS[name](**args), no try/except. A tool raises
    ValueError. What happens to the agent?
Q3. (write code) Write build_tool_result(tool_use_id, content,
    is_error=False) returning the exact user-message dict, then
    print it for "toolu_002" / '{"words": 6}'.

Run: python 18_ai_agents/agent_loop.py
Answers: answers/18_ai_agents.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------
import json

import simulated_client

MODEL = simulated_client.MODEL

# ------------------------------------------------------------------
# Step 1: the tools -- trusted local functions the agent may run.
# FUNCTIONS itself is the allowlist: anything not in it never runs.
# ------------------------------------------------------------------
def get_weather(city):
    # Fake data keeps us offline; the report text below is what the
    # goal asks the agent to count the words of.
    return {"report": "Overcast, 18C, light rain in Paris"}


def word_count(text):
    return {"words": len(text.split())}


def calculator(first, second, operation):
    if operation == "mul":
        return {"result": first * second}
    if operation == "div" and second != 0:
        return {"result": first / second}
    raise ValueError("calculator cannot do " + operation)


FUNCTIONS = {"get_weather": get_weather, "word_count": word_count,
             "calculator": calculator}

TOOL_SCHEMAS = [
    {"name": "get_weather",
     "description": "Weather report for one city.",
     "input_schema": {"type": "object",
                      "properties": {"city": {"type": "string"}},
                      "required": ["city"]}},
    {"name": "word_count",
     "description": "Count the words in a text.",
     "input_schema": {"type": "object",
                      "properties": {"text": {"type": "string"}},
                      "required": ["text"]}},
    {"name": "calculator",
     "description": "Multiply or divide two numbers.",
     "input_schema": {"type": "object",
                      "properties": {"first": {"type": "number"},
                                     "second": {"type": "number"},
                                     "operation": {"type": "string"}},
                      "required": ["first", "second", "operation"]}},
]


# ------------------------------------------------------------------
# Step 2: run a tool safely -- a failed tool is news for the model,
# not a crash.
# ------------------------------------------------------------------
def execute_tool(name, args):
    if name not in FUNCTIONS:
        return "Error: no tool named " + name, True
    try:
        return FUNCTIONS[name](**args), False
    except Exception as err:
        return "Error: " + str(err), True


# ------------------------------------------------------------------
# Step 3: the fake model's whole plan, written down in order. A real
# model improvises exactly this from the messages it re-reads every
# turn -- note how each call uses the result of the one before.
# ------------------------------------------------------------------
PLAN = [
    simulated_client.tool_response("get_weather", {"city": "Paris"},
                                   "toolu_001"),
    simulated_client.tool_response(
        "word_count", {"text": "Overcast, 18C, light rain in Paris"},
        "toolu_002"),
    simulated_client.tool_response(
        "calculator", {"first": 17, "second": 23, "operation": "mul"},
        "toolu_003"),
    simulated_client.text_response(
        "The Paris report has 6 words, and 17 * 23 = 391."),
]


# ------------------------------------------------------------------
# Step 4: THE agent loop -- create, run tools, feed results back.
# ------------------------------------------------------------------
def run_agent(goal, client, max_steps):
    messages = [{"role": "user", "content": goal}]
    for step in range(1, max_steps + 1):
        response = client.create(model=MODEL, max_tokens=1024,
                                 messages=messages, tools=TOOL_SCHEMAS)
        block = response["content"][0]
        if response["stop_reason"] != "tool_use":
            return block["text"]  # plain text: the model is done
        print("step", step, "-> model asks:", block["name"], block["input"])
        result, had_error = execute_tool(block["name"], block["input"])
        print("step", step, "<- tool says:", result)
        messages.append({"role": "assistant",
                         "content": response["content"]})
        tool_result = {"type": "tool_result", "tool_use_id": block["id"],
                       "content": json.dumps(result)}
        if had_error:
            tool_result["is_error"] = True
        messages.append({"role": "user", "content": [tool_result]})
    return "Gave up after " + str(max_steps) + " steps."


goal = ("How many words are in the Paris weather report, "
        "and what is 17 * 23?")
print("GOAL:", goal)
answer = run_agent(goal, simulated_client.SimulatedClient(script=PLAN),
                   max_steps=8)
print("final answer:", answer)

# Guard rail: the plan needs 4 calls, so max_steps=2 stops it safely.
print("same goal, max_steps=2:")
print(" ", run_agent(goal, simulated_client.SimulatedClient(script=PLAN),
                     max_steps=2))
