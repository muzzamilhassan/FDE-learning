"""TOPIC: Match Statements (match / case)
=====================================================================
SCENARIO
--------
Your music app reads text commands from a player bar: "play",
"pause", "stop", plus a volume level as a number. A match
statement routes each command to the right action, replacing a
long tower of elif checks.

TOPIC
-----
- match value: / case pattern: - needs Python 3.10 or newer.
- Cases run top to bottom; the FIRST match wins, no fall-through.
- case 401 | 403 matches either value; case _ catches the rest.
- Gotcha: a bare name in a pattern CAPTURES any value - it does
  not compare against an existing variable.

QUESTIONS
---------
Q1. (predict) What does this print?
      def size(value):
          match value:
              case 1 | 2 | 3:
                  return "small"
              case checked if checked <= 6:
                  return "medium"
              case _:
                  return "large"
      print(size(2), size(5), size(9))
Q2. (bug spot) The user types "off", but "Powering down" never
    prints. Why?
      OFF = "off"
      match "off":
          case OFF:
              print("Powering down")
Q3. (write code) Write respond(command) with match: "start" ->
    "Running", "stop" -> "Stopped", anything else -> "Unknown
    command". Print the result for "start", "stop", "dance".

Run: python 03_control_flow/match.py
Answers: answers/03_control_flow.py
=====================================================================
"""

# ------------------------------------------------------------------
# EXAMPLES
# ------------------------------------------------------------------

def status_message(code):
    match code:
        case 200:
            return "OK"
        case 401 | 403:        # or-pattern: matches either value
            return "Auth Error"
        case 404:
            return "Not Found"
        case _:                # wildcard: catches everything else
            return "Unknown"

for code in (200, 403, 404, 500):
    print(code, "->", status_message(code))

# A guard adds a condition on top of the pattern
def describe(number):
    match number:
        case 0:
            return "zero"
        case checked if checked > 0:    # guard: only positives land here
            return "positive"
        case _:
            return "negative"

print(describe(7), describe(-7), describe(0))    # positive negative zero
