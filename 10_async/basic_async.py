"""TOPIC: Async Basics (async / await)
=====================================================================
SCENARIO
--------
Your weather app fetches forecasts, and each fetch takes a moment.
You do not want the whole app frozen while it waits. Async lets a
task pause ("await") so other work can happen in the meantime.

TOPIC
-----
- `async def` defines a coroutine: a job that can pause.
- Calling it does NOT run it. `await` is what runs it.
- asyncio.run(main()) is the on switch: it runs main() to the end.
- Gotcha: time.sleep blocks everything. Inside async code, wait
  with `await asyncio.sleep`.

QUESTIONS
---------
Q1. (predict)
        async def say_hi():
            print("hi!")
        say_hi()
    Does "hi!" print? What does Python do instead?
Q2. (bug spot)
        async def wait_a_bit():
            time.sleep(1)
            print("done")
    What is wrong here, and what is the async-friendly fix?
Q3. (write code) Write an async greet(name) that sleeps 0.2
    seconds, then returns f"Hi, {name}!". Add a main() that awaits
    it, and start everything with asyncio.run.

Run: python 10_async/basic_async.py
Answers: answers/10_async.py
=====================================================================
"""

import asyncio

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Step 1: `async def` makes a coroutine -- a job that can pause.
async def fetch(label):
    print(f"{label}: starting")
    await asyncio.sleep(0.3)      # a pause, not a frozen block
    print(f"{label}: done")
    return f"{label} data"


# Step 2: asyncio.run(main()) is how async code gets started.
async def main():
    # Calling fetch only BUILDS a job. Nothing has printed yet.
    job = fetch("wind")
    print("built a:", type(job))

    # `await` finally runs the job, pause included.
    result = await job
    print("Got:", result)


if __name__ == "__main__":
    asyncio.run(main())
