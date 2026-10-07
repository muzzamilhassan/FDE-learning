"""
Answers for 12_packages - try the questions first!
"""

import shutil
import sys
import tempfile
from pathlib import Path

# ------------------------------------------------------------------
# package_demo.py
# ------------------------------------------------------------------

# Q1: 1) The library went into a different Python than the one
#     running the script -- usually a .venv that is not active in
#     this terminal. 2) A typo in the import name.

# Q2: textutils has no shout -- an empty __init__.py exports
#     nothing. Fix 1: `from textutils.cleaner import shout` in the
#     script. Fix 2: put that import inside __init__.py (what the
#     lesson demo does).

# Q3:
#     python -m venv .venv
#     .\.venv\Scripts\Activate.ps1     (Windows PowerShell)
#     source .venv/bin/activate        (macOS / Linux)
#     pip install -r requirements.txt


# Bonus: a tiny version of the lesson demo, so the answers run too.
def mini_demo():
    demo_dir = Path(tempfile.mkdtemp(prefix="answer_pkg_"))
    pkg_dir = demo_dir / "textutils"
    pkg_dir.mkdir()

    init_code = "from textutils.cleaner import shout\n"
    (pkg_dir / "__init__.py").write_text(init_code, encoding="utf-8")
    cleaner_code = '''def shout(text):
    return text.upper() + "!"
'''
    (pkg_dir / "cleaner.py").write_text(cleaner_code, encoding="utf-8")

    sys.path.insert(0, str(demo_dir))
    import textutils
    print("shout says:", textutils.shout("answers run too"))
    shutil.rmtree(demo_dir)


if __name__ == "__main__":
    mini_demo()


# ------------------------------------------------------------------
# Run: python answers/12_packages.py
# ------------------------------------------------------------------
