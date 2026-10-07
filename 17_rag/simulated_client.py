"""A fake anthropic SDK so these lessons run offline with no API key.

The lesson code calls SimulatedClient exactly like the real client,
and every reply is a plain dict shaped like the real response. The
client simply plays back the replies you hand it, one per call, so
the "model's" behavior is always visible in the lesson file. To go
live, swap the import for `import anthropic` -- nothing else changes.

REAL CLIENT, for comparison:

    import anthropic

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Hello!"}])
    print(response.content[0].text)  # real SDK: objects, not dicts
"""

MODEL = "claude-sonnet-5-5"


def text_response(text, stop_reason="end_turn"):
    """A reply made of words. "max_tokens" means it was cut off."""
    return {"stop_reason": stop_reason,
            "content": [{"type": "text", "text": text}]}


def tool_response(name, tool_input, call_id="toolu_001"):
    """A reply that asks you to run one tool, then continue."""
    return {"stop_reason": "tool_use",
            "content": [{"type": "tool_use", "id": call_id,
                         "name": name, "input": tool_input}]}


class SimulatedClient:
    """Plays back `script` in order: one reply per create() call."""

    def __init__(self, script):
        self.script = script
        self.calls_made = 0

    def create(self, model, max_tokens, system=None, messages=None,
               tools=None):
        """Same arguments as the real client.messages.create call."""
        if self.calls_made >= len(self.script):
            raise IndexError("SimulatedClient ran out of scripted replies")
        reply = self.script[self.calls_made]
        self.calls_made = self.calls_made + 1
        return reply
