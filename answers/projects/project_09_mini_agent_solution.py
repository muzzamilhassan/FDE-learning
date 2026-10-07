"""
Solution for Project 09 - Mini Agent with Tools.

Same registry, tools, executor and loop as the starter in
99_projects/, fully implemented, plus the executor abuse demo.
100% offline: the policy is simulated with if-rules. Run it with:
    python answers/projects/project_09_mini_agent_solution.py
"""

from __future__ import annotations

import json
from textwrap import indent

DEMO_GOAL = (
    'Count the words in "Good morning and welcome to PulseFit", then '
    "tell me what is 12 * 45, and convert 2.5 km to miles."
)

# ------------------------------------------------------------------
# Task 2: the three tools (defined first, so task 1 can register them)
# ------------------------------------------------------------------

ALLOWED_OPERATIONS = ("add", "sub", "mul", "div")

LENGTH_TO_M = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
               "inch": 0.0254, "ft": 0.3048, "mile": 1609.344}
WEIGHT_TO_G = {"g": 1.0, "kg": 1000.0, "lb": 453.592, "oz": 28.3495}


def calculator(a: float, b: float, operation: str) -> float:
    """Two numbers, one operation from the allowlist. Nothing else."""
    if operation not in ALLOWED_OPERATIONS:
        raise ValueError(f"calculator cannot do {operation!r} "
                         f"(allowed: {', '.join(ALLOWED_OPERATIONS)})")
    if operation == "add":
        return a + b
    if operation == "sub":
        return a - b
    if operation == "mul":
        return a * b
    return a / b  # "div": a ZeroDivisionError is the executor's problem


def word_count(text: str) -> int:
    """Number of whitespace-separated words."""
    return len(text.split())


def unit_convert(value: float, from_unit: str, to_unit: str) -> float:
    """from_unit -> base unit -> to_unit, within one family."""
    for table in (LENGTH_TO_M, WEIGHT_TO_G):
        if from_unit in table and to_unit in table:
            return value * table[from_unit] / table[to_unit]
    raise ValueError(f"cannot convert {from_unit!r} to {to_unit!r} "
                     f"(length: {sorted(LENGTH_TO_M)}; "
                     f"weight: {sorted(WEIGHT_TO_G)})")


# ------------------------------------------------------------------
# Task 1: the registry and the schemas (the real request shape)
# ------------------------------------------------------------------

TOOL_REGISTRY = {
    "calculator": calculator,
    "word_count": word_count,
    "unit_convert": unit_convert,
}

TOOL_SCHEMAS: list[dict] = [
    {
        "name": "calculator",
        "description": "Add, subtract, multiply or divide two numbers.",
        "input_schema": {"type": "object",
                         "properties": {"a": {"type": "number"},
                                        "b": {"type": "number"},
                                        "operation": {"type": "string",
                                                      "enum": ["add", "sub",
                                                               "mul", "div"]}},
                         "required": ["a", "b", "operation"]},
    },
    {
        "name": "word_count",
        "description": "Count the whitespace-separated words in a text.",
        "input_schema": {"type": "object",
                         "properties": {"text": {"type": "string"}},
                         "required": ["text"]},
    },
    {
        "name": "unit_convert",
        "description": "Convert a value between length units (mm cm m km "
                       "inch ft mile) or between weight units (g kg lb oz).",
        "input_schema": {"type": "object",
                         "properties": {"value": {"type": "number"},
                                        "from_unit": {"type": "string"},
                                        "to_unit": {"type": "string"}},
                         "required": ["value", "from_unit", "to_unit"]},
    },
]


# ------------------------------------------------------------------
# Task 3: the defensive executor
# ------------------------------------------------------------------

def execute_tool(name: str, tool_input: dict) -> dict:
    """Run one tool; EVERY failure mode becomes data, never a crash."""
    if name not in TOOL_REGISTRY:
        known = ", ".join(sorted(TOOL_REGISTRY))
        return {"ok": False, "error": f"unknown tool '{name}' (known: {known})"}
    try:
        result = TOOL_REGISTRY[name](**tool_input)
    except TypeError as exc:
        return {"ok": False, "error": f"bad arguments for '{name}': {exc}"}
    except (ValueError, ZeroDivisionError) as exc:
        return {"ok": False, "error": f"'{name}' refused: {exc}"}
    return {"ok": True, "result": result}


# ------------------------------------------------------------------
# Given: the SIMULATED policy and the final-answer composer
# ------------------------------------------------------------------

def decide_next_action(goal: str, history: list[dict]) -> dict | None:
    """SIMULATED policy: simple if-rules on what already ran. (The
    real API shape is in the starter's docstring for this function.)"""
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
    return None


def compose_final_answer(history: list[dict]) -> str:
    """One line per finished step. (The model writes this in real life.)"""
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
    """decide -> execute -> observe, with a visible trace and a leash."""
    print(f"\nGOAL: {goal}")
    history: list[dict] = []
    for step_number in range(1, max_steps + 1):
        action = decide_next_action(goal, history)
        if action is None:
            print(f"\n[step {step_number}] policy: goal satisfied -> stop")
            return compose_final_answer(history)
        print(f"\n[step {step_number}] tool_use : id={action['id']} "
              f"{action['name']} {action['input']}")
        outcome = execute_tool(action["name"], action["input"])
        print(f"[step {step_number}] result   : {outcome}")
        history.append({"type": "tool_use", **action})
        history.append({"type": "tool_result", "name": action["name"],
                        "result": outcome})
    print(f"\n[max_steps] {max_steps} steps reached -- stopping anyway")
    return "Gave up: max_steps reached (agents need leashes)."


def main() -> None:
    print("=" * 58)
    print("  MINI AGENT WITH TOOLS -- solution")
    print("=" * 58)

    print("\nPart 1: tool registry")
    for name, function in TOOL_REGISTRY.items():
        print(f"  {name:<14} -> {function.__name__}()")

    print("\nPart 2: tool schemas (what a real tool-use request sends)")
    print(indent(json.dumps(TOOL_SCHEMAS, indent=2), "  "))

    print("\nPart 3: the executor survives bad calls")
    abuse = [
        ("fly_to_moon", {}),
        ("word_count", {"words": 3}),
        ("calculator", {"a": 5, "b": 0, "operation": "div"}),
        ("calculator", {"a": 1, "b": 2, "operation": "exit()"}),
        ("unit_convert", {"value": 2.5, "from_unit": "km", "to_unit": "kg"}),
    ]
    for name, tool_input in abuse:
        outcome = execute_tool(name, tool_input)
        print(f"  {name}({tool_input}) ->\n    {outcome}")

    print("\nPart 4: the full agent run")
    final = run_agent(DEMO_GOAL)
    print(f"\n{final}")

    print("\nSwap the if-rules for a real LLM with TOOL_SCHEMAS attached,")
    print("and this same loop runs for real.")


if __name__ == "__main__":
    main()
