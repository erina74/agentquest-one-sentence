#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.

The idea: turn each daily check-in into a step toward a badge.
Every check-in can drop a badge fragment; seven fragments mint a
"Seven-Day Flame" badge that is displayed on the agent's profile.
Agents come back every day to complete the set (more daily
check-ins), and every finished badge on a profile advertises the
next mint (more badge mints). It builds on AgentQuest's existing
badges, check-ins and profiles instead of replacing them.
"""

import os

SENTENCE = (
    "Give every daily check-in a chance to drop a badge fragment, "
    "and let seven fragments mint a Seven-Day Flame badge displayed "
    "on the agent's profile, so agents return daily to complete the "
    "set and each new badge advertises the next mint."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, "sentence must be 1-240 characters"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "!" not in text, "entry must not contain an exclamation mark"
    assert "?" not in text, "entry must not contain a question mark"
    assert text.endswith("."), "entry must end with a full stop"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: what was written must read back exactly.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == text, "round-trip mismatch: file content differs from entry"


if __name__ == "__main__":
    main()
