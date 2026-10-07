"""TOPIC: Virtual Environments, pip, and Packages
=====================================================================
SCENARIO
--------
You download a side project that needs an older library, while your
main project needs the newest one. A virtual environment gives each
project its own private libraries. And a package? Just a folder of
Python files you can import -- the demo below builds one.

TOPIC
-----
- A venv is a private set of libraries for one project. Create it
  with `python -m venv .venv`, then activate it in your terminal.
- pip installs into it: `pip install requests`. `pip freeze >
  requirements.txt` saves versions for later.
- A package is a folder of modules with an __init__.py inside.
- Gotcha: ModuleNotFoundError usually means the library went into a
  different Python than the one running your script.

QUESTIONS
---------
Q1. (predict) You installed requests yesterday, but today your
    script prints ModuleNotFoundError: requests. Name the two most
    likely causes.
Q2. (bug spot)
        # textutils/__init__.py is empty,
        # cleaner.py defines shout
        import textutils
        print(textutils.shout("hi"))
    Why does this crash, and what are the two ways to fix it?
Q3. (write code) Write the terminal commands that take a brand-new
    machine to a working project: create a venv, activate it (pick
    your system), and install from requirements.txt.

Run: python 12_packages/package_demo.py
Answers: answers/12_packages.py
=====================================================================
"""

import shutil
import sys
import tempfile
from pathlib import Path

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# The venv and pip commands live in your terminal. This demo BUILDS
# a real mini-package with no installs, so you can see what one is.

# Step 1: make a throwaway folder to build the package in.
demo_dir = Path(tempfile.mkdtemp(prefix="pkg_demo_"))

# Step 2: a package is just a folder. Create one called textutils.
pkg_dir = demo_dir / "textutils"
pkg_dir.mkdir()

# Step 3: __init__.py marks the folder as a package. It re-exports
# shout, so users can call textutils.shout directly.
init_code = "from textutils.cleaner import shout\n"
(pkg_dir / "__init__.py").write_text(init_code, encoding="utf-8")

# Step 4: any .py file inside the folder becomes a module.
cleaner_code = '''def shout(text):
    return text.upper() + "!"
'''
(pkg_dir / "cleaner.py").write_text(cleaner_code, encoding="utf-8")

# Step 5: let Python search the demo folder too, then import.
sys.path.insert(0, str(demo_dir))
import textutils

print("shout says:", textutils.shout("packages are folders"))

# Step 6: delete the throwaway folder.
shutil.rmtree(demo_dir)
