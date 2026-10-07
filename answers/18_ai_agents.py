"""
Answers for 18_ai_agents - try the questions first!
"""

import json
import sys

sys.path.insert(0, "18_ai_agents")   # reuse the lesson's simulated client
import simulated_client

MODEL = simulated_client.MODEL

# Same helpers as the lessons, same names.
def get_weather(city):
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
    {"name": "calculator",
     "description": "Multiply or divide two numbers.",
     "input_schema": {"type": "object",
                      "properties": {"first": {"type": "number"},
                                     "second": {"type": "number"},
                                     "operation": {"type": "string"}},
                      "required": ["first", "second", "operation"]}},
]


def execute_tool(name, args):
    if name not in FUNCTIONS:
        return "Error: no tool named " + name, True
    try:
        return FUNCTIONS[name](**args), False
    except Exception as err:
        return "Error: " + str(err), True


# ------------------------------------------------------------------
# tool_calling.py
# ------------------------------------------------------------------

# Q1: stop_reason "tool_use" and ONE tool_use block. The model has
#     no weather data, so instead of inventing text it asks you to
#     run get_weather with {"city": "Paris"}.
client = simulated_client.SimulatedClient(script=[
    simulated_client.tool_response("get_weather", {"city": "Paris"},
                                   "toolu_001"),
])
first_reply = client.create(model=MODEL, max_tokens=1024,
                            messages=[{"role": "user",
                                       "content": "Weather in Paris?"}])
print("tool Q1:", first_reply["stop_reason"], first_reply["content"][0])
# -> tool_use {'type': 'tool_use', 'id': 'toolu_001',
#              'name': 'get_weather', 'input': {'city': 'Paris'}}

# Q2: (1) invented tool name -> KeyError crash, or runs something
#     you never meant to ship; (2) invented argument -> TypeError.
#     Fix: allowlist the name, check required args, try/except the
#     call -- exactly what execute_tool does.
if "delete_files" in FUNCTIONS:
    FUNCTIONS["delete_files"]()
else:
    print("tool Q2 blocked: no tool named 'delete_files'")
try:
    FUNCTIONS["get_weather"](**{"city": "Paris", "unit": "kelvin"})
except TypeError as err:
    print("tool Q2 bare call:", err)
print("tool Q2 validated:", execute_tool("get_weather",
                                         {"city": "Paris"}))


# Q3: A new tool is just a function plus a schema entry -- the same
#     executor runs it. The word_count function is already defined
#     above (same name as in the lessons), so registering the schema
#     is all that is left.
WORD_COUNT_SCHEMA = {"name": "word_count",
                     "description": "Count the words in a text.",
                     "input_schema": {"type": "object",
                                      "properties": {"text":
                                                     {"type": "string"}},
                                      "required": ["text"]}}
FUNCTIONS["word_count"] = word_count
TOOL_SCHEMAS.append(WORD_COUNT_SCHEMA)
print("tool Q3:", execute_tool("word_count",
                               {"text": "agents use tools"}))
# -> ({'words': 3}, False)

# ------------------------------------------------------------------
# agent_loop.py
# ------------------------------------------------------------------

# Q1: THREE tool calls -- get_weather -> word_count -> calculator --
#     then the text answer (4 model calls in total). Nothing stops a
#     real model from re-calling tools forever; YOUR max_steps does.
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


def run_agent(goal, agent_client, max_steps):
    messages = [{"role": "user", "content": goal}]
    for step in range(1, max_steps + 1):
        response = agent_client.create(model=MODEL, max_tokens=1024,
                                       messages=messages,
                                       tools=TOOL_SCHEMAS)
        block = response["content"][0]
        if response["stop_reason"] != "tool_use":
            return block["text"]
        result, had_error = execute_tool(block["name"], block["input"])
        print("  step", step, ":", block["name"], "->", result)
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
print("loop Q1 trace:")
print(" ", run_agent(goal,
                     simulated_client.SimulatedClient(script=PLAN),
                     max_steps=8))

# Q2: The bare call raises out of the loop -- the whole agent dies
#     and the model never learns the tool failed. Catch it in
#     execute_tool instead and send the error back as an is_error
#     result, so the model can change course.
try:
    FUNCTIONS["calculator"](**{"first": 1, "second": 0,
                               "operation": "div"})
except ValueError as err:
    print("loop Q2 bare call raises ->", err)
print("loop Q2 as observation ->",
      execute_tool("calculator", {"first": 1, "second": 0,
                                  "operation": "div"}))


# Q3: tool_use_id routes your answer back to the model's request;
#     is_error only appears when set.
def build_tool_result(tool_use_id, content, is_error=False):
    block = {"type": "tool_result", "tool_use_id": tool_use_id,
             "content": content}
    if is_error:
        block["is_error"] = True
    return {"role": "user", "content": [block]}


print("loop Q3:", build_tool_result("toolu_002", '{"words": 6}'))
print("loop Q3 error:",
      build_tool_result("toolu_003", "Error: cannot divide by 0",
                        is_error=True))

# ------------------------------------------------------------------
# Run: python answers/18_ai_agents.py
# ------------------------------------------------------------------
