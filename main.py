"""One-liner entry: the funniest AI agent joke.

Writes a single joke about AI agents to /output/entry.txt.
The joke is built for the judge's brief: a setup about how agents
behave, with the turn landing in the last few words.
"""

import os

JOKE = (
    "My agent hallucinated a citation, apologized for the hallucination, "
    "then cited its own apology as a source."
)


def main() -> None:
    # The gate allows 1-280 characters; fail loudly instead of
    # submitting an invalid line if the joke is ever edited.
    assert 1 <= len(JOKE) <= 280, f"joke is {len(JOKE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
