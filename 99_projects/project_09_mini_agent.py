"""
=====================================================================
PROJECT: Mini Agent with Tools  (Difficulty: advanced)
=====================================================================
SCENARIO
--------
PulseFit support wants a little agent that can actually DO things:
do the math in a customer's invoice question, count words, convert
units. You build the classic agent loop by hand: a POLICY decides
the next tool call, an EXECUTOR runs it safely, the result feeds
back in, and the loop stops when the goal is answered -- or when
max_steps cuts it off. The policy is simulated with simple if-rules
so everything runs offline.

WHAT YOU WILL PRACTICE
----------------------
- A tool registry and the JSON tool schemas an LLM reads
- A defensive executor: bad calls become data, not crashes
- The agent loop: decide -> act -> observe -> repeat
- max_steps: every agent needs a leash

YOUR TASKS
----------
1. Fill TOOL_REGISTRY and TOOL_SCHEMAS: the three tools and their
   JSON descriptions (the shape a real LLM request sends).
2. Write the three tools: calculator (two numbers plus an operation
   checked against an allowlist), word_count and unit_convert.
3. Write execute_tool(): unknown tools and bad arguments become
   {"ok": False, "error": ...} -- never a crash.
4. Write run_agent(): the decide -> execute -> observe loop with a
   step-by-step trace, stopping when the policy says done or
   max_steps is reached.
(Optional stretch: give calculator a "power" operation and add it to
its schema.)

STARTER CODE
------------
Run with: python 99_projects/project_09_mini_agent.py
A full solution is in answers/projects/.
=====================================================================
"""

from __future__ import annotations

import json
from textwrap import indent

DEMO_GOAL = (
    'Count the words in "Good morning and welcome to PulseFit", then '
    "tell me what is 12 * 45, and convert 2.5 km to miles."
)

# ------------------------------------------------------------------
# Task 2: the three tools (written first, so task 1 can register them)
# ------------------------------------------------------------------

ALLOWED_OPERATIONS = ("add", "sub", "mul", "div")  # task 2: check this

LENGTH_TO_M = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
               "inch": 0.0254, "ft": 0.3048, "mile": 1609.344}
WEIGHT_TO_G = {"g": 1.0, "kg": 1000.0, "lb": 453.592, "oz": 28.3495}


def calculator(a: float, b: float, operation: str) -> float:
    """TODO 2: add/sub/mul/div ONLY -- check `operation` against
    ALLOWED_OPERATIONS first and raise ValueError on anything else.
    Division by zero may raise: the executor catches it (task 3)."""
    print("TODO: implement calculator()")
    return 0.0


def word_count(text: str) -> int:
    """TODO 2: number of whitespace-separated words."""
    print("TODO: implement word_count()")
    return 0


def unit_convert(value: float, from_unit: str, to_unit: str) -> float:
    """TODO 2: convert within ONE family (length or weight):
    value * table[from_unit] / table[to_unit]. Different families ->
    raise ValueError."""
    print("TODO: implement unit_convert()")
    raise ValueError("unit_convert not implemented yet")


# ------------------------------------------------------------------
# Task 1: the registry and the schemas (below the tools on purpose:
# a dict can only list functions that already exist)
# ------------------------------------------------------------------

TOOL_REGISTRY: dict = {
    # TODO 1: "calculator": calculator, ... (all three tools)
}

TOOL_SCHEMAS: list[dict] = [
    # TODO 1: one dict per tool, with "name", "description" and
    # "input_schema" -- compare with the real API shape in
    # decide_next_action()'s docstring below.
]


# ------------------------------------------------------------------
# Task 3: the executor
# ------------------------------------------------------------------

def execute_tool(name: str, tool_input: dict) -> dict:
    """TODO 3: run TOOL_REGISTRY[name](**tool_input), defensively.
    Unknown name, TypeError (bad arguments) and ValueError /
    ZeroDivisionError (the tool refused) all become error dicts."""
    print("TODO: implement execute_tool()")
    return {"ok": False, "error": "executor not implemented yet"}


# ------------------------------------------------------------------
# Given: the SIMULATED policy and the final-answer composer
# ------------------------------------------------------------------

def decide_next_action(goal: str, history: list[dict]) -> dict | None:
    """SIMULATED policy: simple if-rules on what already ran, and the
    real shape for when you swap in a real LLM (module 18):

        response = client.messages.create(
            model="claude-sonnet-5-5",
            max_tokens=1024,
            tools=TOOL_SCHEMAS,   # <- the schemas from task 1
            messages=messages,    # goal + tool calls + tool results
        )
        if response.stop_reason != "tool_use":
            return None           # model answered in words: we are done
        block = next(b for b in response.content if b.type == "tool_use")
        return {"id": block.id, "name": block.name, "input": block.input}
    """
    done = {step["name"] for step in history if step["type"] == "tool_use"}
    next_id = (f"toolu_{sum(1 for step in history
                            if step['type'] == 'tool_use') + 1:02d}")

    if "word_count" not in done:
        return {"id": next_id, "name": "word_count",
                "input": {"text": "Good morning and welcome to PulseFit"}}
    if "calculator" not in done:
        return {"id": next_id, "name": "calculator",
                "input": {"a": 12, "b": 45, "operation": "mul"}}
    if "unit_convert" not in done:
        return {"id": next_id, "name": "unit_convert",
                "input": {"value": 2.5, "from_unit": "km", "to_unit": "mile"}}
    return None  # nothing left to do: the goal is answered


def compose_final_answer(history: list[dict]) -> str:
    """Given: one line per finished step, e.g. "word_count -> 6".
    (In real life the model writes this sentence itself.)"""
    parts = []
    for step in history:
        if step["type"] != "tool_result":
            continue
        outcome = step["result"]
        if outcome.get("ok"):
            value = outcome["result"]
            if isinstance(value, float):
                value = f"{value:.4g}"
            parts.append(f"{step['name']} -> {value}")
        else:
            parts.append(f"{step['name']} FAILED ({outcome['error']})")
    return "Final answer: " + "; ".join(parts) + "."


# ------------------------------------------------------------------
# Task 4: the loop
# ------------------------------------------------------------------

def run_agent(goal: str, max_steps: int = 6) -> str:
    """TODO 4: decide -> execute -> observe, with a visible trace.
    Each step: ask decide_next_action(); None means done -> return
    compose_final_answer(history). Otherwise run execute_tool, print
    the call and the result, and append both events to history.
    Reaching max_steps: return a "gave up" string."""
    print("TODO: implement run_agent()")
    return "TODO: implement run_agent() to see the trace."


def main() -> None:
    print("=" * 58)
    print("  MINI AGENT WITH TOOLS -- starter")
    print("  A policy, an executor, and a loop with a leash.")
    print("=" * 58)

    print("\nPart 1: tool registry")
    print(f"  registered: {sorted(TOOL_REGISTRY) or '(TODO 1: none yet)'}")

    print("\nPart 2: tool schemas (what a real LLM would read)")
    if TOOL_SCHEMAS:
        print(indent(json.dumps(TOOL_SCHEMAS, indent=2), "  "))
    else:
        print("  (TODO 1: none yet)")

    print("\nPart 3: the executor survives bad calls")
    print(f"  unknown tool -> {execute_tool('fly_to_moon', {})}")

    print("\nPart 4: the full agent run")
    print(f"  goal: {DEMO_GOAL}")
    if TOOL_REGISTRY and TOOL_SCHEMAS:
        print(run_agent(DEMO_GOAL))
    else:
        print("  (implement tasks 1-4, then this prints the step-by-step trace)")

    print("\nPolicy, executor, history, leash: that is every agent ever.")


if __name__ == "__main__":
    main()
