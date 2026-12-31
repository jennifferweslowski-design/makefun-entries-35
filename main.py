"""Write the bus's one-sentence excuse to the output directory."""

import os

SENTENCE = (
    "I drove right past your stop because after fourteen red lights "
    "and one passenger ringing my bell for a laugh, I needed one "
    "clean stretch of road where nobody asked me for anything."
)


def output_path() -> str:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def validate(sentence: str) -> None:
    """Guard the brief: one sentence only, spoken by the bus itself."""
    if not 1 <= len(sentence) <= 200:
        raise ValueError("sentence must be 1-200 characters long")
    if sentence != sentence.strip() or "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be one unpadded line")
    terminators = sum(sentence.count(mark) for mark in ".!?")
    if terminators != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")
    if not sentence.startswith("I "):
        raise ValueError("sentence must speak as the bus itself")
    if "past your stop" not in sentence:
        raise ValueError("sentence must own up to passing the stop")
    if " because " not in sentence:
        raise ValueError("an excuse must give its reason")
    lowered = sentence.lower()
    for banned in ("the bus", "the driver", "he drove", "she drove"):
        if lowered.startswith(banned):
            raise ValueError("sentence must not drift into narration")


def main() -> None:
    validate(SENTENCE)
    target = output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
