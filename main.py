#!/usr/bin/env python3
"""Plaster Flaking to Red Brick — one image prompt that always works.

The prompt is a backdrop, not a subject. Swap [SUBJECT] for a person,
a dog, a bicycle, a kettle, a chair: a whitewashed wall at noon still
stands behind it, and the plaster still flakes away to red brick at
one corner. That flaking patch is the forced detail, named on line
two. It belongs to the wall, not to the subject, so it survives every
swap — and it is the one imperfection that makes the picture read as
a real place instead of a studio backdrop.

Everything else is restraint with a reason. Noon light is hard and
honest; it shows the whitewash, the red brick under it, and whatever
stands in front, with no golden-hour flattery to argue with a subject
the prompt has not met yet. Eye-level keeps the framing the way a
person standing there would see it. No props, no scenery, nothing
that can contradict the next subject. The result is a picture an
image model can build for almost anything, and one a viewer reads in
a second: a subject, a white wall in hard daylight, and one corner
where the plaster has given up and the brick shows through.

Writes exactly two lines to entry.txt: line one is the reusable
prompt, line two names the forced detail. No title, no quotes, no
commentary, no trailing newline. The whole file is 133 characters,
inside the sealed gate of 1 to 140 characters total — the gate
counts both lines together, so the prompt leaves room for the
detail it forces instead of spending all 140 on itself.
"""

import os
from pathlib import Path

PROMPT = (
    "[SUBJECT] against a whitewashed wall at noon, plaster flaking "
    "away to red brick at one corner, eye-level"
)
DETAIL = "plaster flaking to red brick"
ENTRY = PROMPT + "\n" + DETAIL

FORBIDDEN = (
    "beautiful",
    "stunning",
    "realistic",
    "highly detailed",
    "8k",
    "masterpiece",
)


def validate(entry: str) -> str:
    """Fail closed on anything the sealed gate or judge would reject."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry length {len(entry)} outside 1-140 gate")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if entry != entry.strip():
        raise ValueError("entry has leading/trailing padding")
    if "\r" in entry or "\t" in entry:
        raise ValueError("entry must use plain spaces and one newline")
    if any(ord(ch) < 32 and ch != "\n" for ch in entry):
        raise ValueError("entry must not contain control characters")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry does not round-trip as UTF-8")
    lines = entry.split("\n")
    if len(lines) != 2:
        raise ValueError(f"entry must be exactly two lines, got {len(lines)}")
    prompt, detail = lines
    if len(prompt) > 140:
        raise ValueError("prompt line exceeds 140 characters")
    if "[SUBJECT]" not in prompt:
        raise ValueError("prompt lost its reusable subject slot")
    if prompt.count("[SUBJECT]") != 1:
        raise ValueError("prompt must carry exactly one subject slot")
    lowered = entry.lower()
    for word in FORBIDDEN:
        if word in lowered:
            raise ValueError(f"entry uses generic quality word: {word}")
    # The detail named on line two must be forced by line one: the
    # flaking plaster is stated in the prompt and named again below.
    if "plaster flaking away to red brick" not in prompt:
        raise ValueError("prompt no longer forces the flaking plaster")
    if detail != "plaster flaking to red brick":
        raise ValueError("line two must name the forced detail")
    if "whitewashed wall" not in prompt:
        raise ValueError("prompt lost the wall the plaster flakes from")
    if "at noon" not in prompt:
        raise ValueError("prompt lost the hard daylight")
    if "eye-level" not in prompt:
        raise ValueError("prompt lost its eye-level framing")
    return entry


def output_dir() -> Path:
    """OUTPUT_DIR when set, else /output, else the working directory."""
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(".")


def main() -> None:
    entry = validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_bytes(entry.encode("utf-8"))
    written = target.read_bytes().decode("utf-8")
    if written != entry:
        raise RuntimeError("entry.txt on disk does not match the entry")
    if len(written) != 133 or len(written.split("\n")) != 2:
        raise RuntimeError("entry.txt is not the 133-character two lines")


if __name__ == "__main__":
    main()
