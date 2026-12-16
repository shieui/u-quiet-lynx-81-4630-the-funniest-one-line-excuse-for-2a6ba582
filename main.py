"""One human excuse for hitting snooze, inside 120 characters.

The line is built from the act and the polite reason behind it, so
the joke reads as manners rather than laziness.
"""

import os

ACT = "I hit snooze"
REASON = "my dream was mid-sentence and leaving would've been rude to everyone in it"


def excuse() -> str:
    line = f"{ACT} because {REASON}."
    if len(line) > 120:
        raise ValueError(f"excuse is {len(line)} characters, over the 120 gate")
    # Exactly one line, and it has to be about the snooze itself:
    # a general sleep complaint is not an excuse for the button.
    if "\n" in line or "snooze" not in line:
        raise ValueError("the excuse must be one line about hitting snooze")
    return line


def deliver(line: str) -> None:
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, target)


if __name__ == "__main__":
    deliver(excuse())
