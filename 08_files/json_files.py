"""TOPIC: JSON Files
=====================================================================
SCENARIO
--------
Your app remembers user preferences: theme, volume, notification
switches. On exit it saves them to settings.json, and on startup
it loads them back, so everything looks as the user left it.

TOPIC
-----
- json.dumps(obj) makes a JSON string; json.loads(text) turns it
  back into a Python object.
- json.dump(obj, f) and json.load(f) do the same directly with a
  file.
- Types convert automatically: True -> true, None -> null, dicts
  -> objects, lists -> arrays. indent=2 keeps files readable.
- Gotcha: JSON keys are ALWAYS strings - the key 1 comes back "1".

QUESTIONS
---------
Q1. (predict) What does this print?
        print(json.dumps({"ok": True, "count": 2, "tags": None}))

Q2. (bug spot) Why does the last line raise a KeyError?
        saved = json.dumps({1: "one"})
        loaded = json.loads(saved)
        print(loaded[1])

Q3. (write code) Save {"theme": "dark", "volume": 80} to
    settings.json with indent=2, load it back, and print the
    theme.

Run: python 08_files/json_files.py
Answers: answers/08_files.py
=====================================================================
"""

import json
import shutil
from pathlib import Path

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# A tiny demo folder that cleans up after itself
DEMO_DIR = Path(__file__).parent / "demo_files"

try:
    if DEMO_DIR.exists():
        shutil.rmtree(DEMO_DIR)      # fresh start so runs are identical
    DEMO_DIR.mkdir()

    settings = {"theme": "dark", "volume": 80, "notifications": True}

    # dumps / loads work with STRINGS (handy for APIs and messages)
    as_text = json.dumps(settings, indent=2)
    print("--- JSON string ---")
    print(as_text)

    back = json.loads(as_text)
    print("theme:", back["theme"])

    # dump / load work directly with FILES (handy for saving to disk)
    path = DEMO_DIR / "settings.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)

    with open(path, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    print("--- loaded from file ---")
    print(loaded)

    # the type mapping happens for you
    print(json.dumps({"on": True, "off": False, "x": None}))

finally:
    if DEMO_DIR.exists():
        shutil.rmtree(DEMO_DIR)      # leave no demo files behind
