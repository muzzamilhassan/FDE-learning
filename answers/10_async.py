"""
Answers for 10_async - try the questions first!
"""

import asyncio

# ------------------------------------------------------------------
# basic_async.py
# ------------------------------------------------------------------

# Q1: "hi!" does NOT print. Calling an async function only builds a
#     coroutine -- Python warns it "was never awaited". `await` is
#     what runs it.

# Q2: time.sleep blocks the ENTIRE loop: nothing else can run during
#     it. Inside async code wait with `await asyncio.sleep(1)`.

# Q3:

async def greet(name):
    await asyncio.sleep(0.2)     # pretend short wait
    return f"Hi, {name}!"


async def basic_main():
    print(await greet("Sam"))


# ------------------------------------------------------------------
# concurrent_tasks.py
# ------------------------------------------------------------------

# Q1: ['task 1 done', 'task 2 done'] -- gather returns results in
#     the order you passed the jobs in, not the finishing order.

# Q2: A coroutine object like <coroutine ...>, not a list: nothing
#     ran at all. The fix is one word -- `await` in front.

# Q3:

async def fetch(page):
    await asyncio.sleep(0.2)
    return f"{page} fetched"


async def concurrent_main():
    results = await asyncio.gather(fetch("a"), fetch("b"), fetch("c"))
    print(results)


if __name__ == "__main__":
    asyncio.run(basic_main())
    asyncio.run(concurrent_main())


# ------------------------------------------------------------------
# Run: python answers/10_async.py
# ------------------------------------------------------------------
