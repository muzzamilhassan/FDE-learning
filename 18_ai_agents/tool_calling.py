"""TOPIC: Tool Calling -- Giving a Language Model Hands
=====================================================================
SCENARIO
--------
You ask your assistant "What is the weather in Paris?" and it
confidently invents a forecast -- it only predicts plausible text.
A TOOL is a real function the model may ASK you to run: it sends a
structured request, you run your trusted function, and pass the
result back for the final answer.

TOPIC
-----
- A tool = name + description + input_schema: the arguments the
  model is allowed to fill in.
- One call, two outcomes: text (done) OR stop_reason "tool_use" with
  a tool_use block -- run it, send back a tool_result, call again.
- The model never runs code. Your code runs your functions, so
  results come from trusted Python, not from guessed text.
- Gotcha: the model can invent a tool name or an argument -- check
  both against your registry before running anything.

QUESTIONS
---------
Q1. (predict) The FIRST create() call in Step 4: what stop_reason
    comes back, and what is inside the content block?
Q2. (bug spot) An executor that only does FUNCTIONS[name](**args):
    name two ways the model can break it, and the fix used here.
Q3. (write code) Add a word_count tool: the function plus a
    TOOL_SCHEMAS entry, then run
    execute_tool("word_count", {"text": "agents use tools"}).

Run: python 18_ai_agents/tool_calling.py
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
# Step 1: the real functions -- trusted, local, offline.
# ------------------------------------------------------------------
def get_weather(city):
    # Fake table keeps the lesson offline; the model only ever sees
    # the returned dict, never this code.
    reports = {"Paris": "Overcast, 18C, light rain", "Tokyo": "Sunny, 26C"}
    return {"report": reports.get(city.title(), "Clear, 21C")}


def calculator(first, second, operation):
    if operation == "add":
        return {"result": first + second}
    if operation == "mul":
        return {"result": first * second}
    raise ValueError("calculator cannot do " + operation)


FUNCTIONS = {"get_weather": get_weather, "calculator": calculator}

# ------------------------------------------------------------------
# Step 2: the tool schemas -- what we TELL the model about each one.
# ------------------------------------------------------------------
TOOL_SCHEMAS = [
    {"name": "get_weather",
     "description": "Weather report for one city.",
     "input_schema": {"type": "object",
                      "properties": {"city": {"type": "string"}},
                      "required": ["city"]}},
    {"name": "calculator",
     "description": "Add or multiply two numbers.",
     "input_schema": {"type": "object",
                      "properties": {"first": {"type": "number"},
                                     "second": {"type": "number"},
                                     "operation": {"type": "string"}},
                      "required": ["first", "second", "operation"]}},
]


# ------------------------------------------------------------------
# Step 3: run a tool safely. Anything the model got wrong comes back
# as an error note instead of a crash.
# ------------------------------------------------------------------
def execute_tool(name, args):
    if name not in FUNCTIONS:
        return "Error: no tool named " + name, True
    for tool in TOOL_SCHEMAS:
        if tool["name"] == name:
            for key in tool["input_schema"]["required"]:
                if key not in args:
                    return "Error: missing argument " + key, True
    try:
        return FUNCTIONS[name](**args), False
    except Exception as err:
        return "Error: " + str(err), True


# ------------------------------------------------------------------
# Step 4: one full tool-call cycle. The script is what the fake
# model says: first it asks for the weather, then it answers.
# ------------------------------------------------------------------
client = simulated_client.SimulatedClient(script=[
    simulated_client.tool_response("get_weather", {"city": "Paris"},
                                   "toolu_001"),
    simulated_client.text_response("In Paris it is Overcast, 18C, "
                                   "light rain."),
])

messages = [{"role": "user", "content": "What is the weather in Paris?"}]
response = client.create(model=MODEL, max_tokens=1024,
                         messages=messages, tools=TOOL_SCHEMAS)

block = response["content"][0]
print("model asks:", block["name"], block["input"])

# Run the requested tool, then hand the result back to the model.
result, had_error = execute_tool(block["name"], block["input"])
print("tool says:", result)

messages.append({"role": "assistant", "content": response["content"]})
tool_result = {"type": "tool_result", "tool_use_id": block["id"],
               "content": json.dumps(result)}
if had_error:
    tool_result["is_error"] = True
messages.append({"role": "user", "content": [tool_result]})

response = client.create(model=MODEL, max_tokens=1024,
                         messages=messages, tools=TOOL_SCHEMAS)
print("final     :", response["stop_reason"], "-",
      response["content"][0]["text"])

# ------------------------------------------------------------------
# Step 5: the model can invent names and arguments -- validate.
# ------------------------------------------------------------------
print("gotcha:", execute_tool("delete_everything", {}))
print("gotcha:", execute_tool("get_weather",
                              {"city": "Paris", "unit": "kelvin"}))
