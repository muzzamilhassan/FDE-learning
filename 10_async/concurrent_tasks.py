"""TOPIC: Running Tasks at the Same Time (asyncio.gather)
=====================================================================
SCENARIO
--------
Your gallery app downloads three pictures. Downloading them one by
one takes all three waits added together. Starting them together
only takes as long as the SLOWEST one -- gather does that for you.

TOPIC
-----
- `await asyncio.gather(a(), b(), c())` starts all the jobs at the
  same time and waits until every one has finished.
- Results come back in the order you passed the jobs in, not the
  order they finished.
- Total time is the slowest job, not the sum of all the waits.
- Gotcha: gather needs `await` in front of it. Without it, nothing
  runs and you are holding an unstarted job, not results.

QUESTIONS
---------
Q1. (predict)
        async def task(number):
            await asyncio.sleep(0.1)
            return f"task {number} done"

        results = await asyncio.gather(task(1), task(2))
        print(results)
    What list prints?
Q2. (bug spot)
        results = asyncio.gather(task(1), task(2))
        print(results)
    (no `await`!) What prints instead of the results, and what one
    word fixes it?
Q3. (write code) Write an async fetch(page) that sleeps 0.2 seconds
    and returns f"{page} fetched". Use gather on "a", "b", "c" in
    main() and print the results list.

Run: python 10_async/concurrent_tasks.py
Answers: answers/10_async.py
=====================================================================
"""

import asyncio
import time

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

# Step 1: a fake download -- wait a bit, report, return a result.
async def download(name, seconds):
    await asyncio.sleep(seconds)
    print(f"  finished: {name}")
    return f"{name} ok"


# Step 2: start all three at once, wait for every one to finish.
async def main():
    start = time.perf_counter()
    # cat.png finishes first, yet keeps its first place in the list.
    results = await asyncio.gather(
        download("dog.png", 0.4),
        download("cat.png", 0.1),
        download("bird.png", 0.3),
    )
    elapsed = time.perf_counter() - start
    print("Results:", results)
    print(f"Total: {elapsed:.2f}s -- the slowest wait, not 0.8s")


if __name__ == "__main__":
    asyncio.run(main())
