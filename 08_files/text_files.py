"""TOPIC: Text Files
=====================================================================
SCENARIO
--------
You are building a tiny study journal. Each evening the app saves
your notes to a plain text file, and each morning it prints them
back so you can review yesterday before starting fresh.

TOPIC
-----
- open(path, mode): "w" writes (and WIPES what was there), "a"
  appends to the end, "r" reads.
- with open(...) as f: closes the file automatically, even when
  errors happen.
- f.write(text) writes exactly what you give it - it never adds a
  newline, so put "\n" in yourself.
- Gotcha: opening the same file with "w" again wipes it - use "a"
  to add to what is already there.

QUESTIONS
---------
Q1. (predict) What does the print show?
        with open("out.txt", "w") as f:
            f.write("hi")
            f.write("there")
        with open("out.txt", "r") as f:
            print(f.read())

Q2. (bug spot) The coder expected log.txt to contain "startend".
    What does it contain instead, and why?
        with open("log.txt", "w") as f:
            f.write("start")
        with open("log.txt", "w") as f:
            f.write("end")

Q3. (write code) Append "Done for today" to journal.txt (create
    the file if it is missing), then print the whole file.

Run: python 08_files/text_files.py
Answers: answers/08_files.py
=====================================================================
"""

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

    journal = DEMO_DIR / "journal.txt"

    # "w" creates the file - or WIPES it if it already exists
    with open(journal, "w", encoding="utf-8") as f:
        f.write("Day 1: learned open()\n")
        f.write("Day 2: learned with blocks\n")

    # "a" keeps what is there and adds to the end
    with open(journal, "a", encoding="utf-8") as f:
        f.write("Day 3: reviewed it all\n")

    # .read() gives the whole file back as one string
    with open(journal, "r", encoding="utf-8") as f:
        print("--- whole file ---")
        print(f.read())

    # looping reads line by line - better for big files
    with open(journal, "r", encoding="utf-8") as f:
        print("--- line by line ---")
        for number, line in enumerate(f, start=1):
            print(number, line.strip())

finally:
    if DEMO_DIR.exists():
        shutil.rmtree(DEMO_DIR)      # leave no demo files behind
