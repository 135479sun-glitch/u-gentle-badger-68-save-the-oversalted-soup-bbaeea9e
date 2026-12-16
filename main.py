#!/usr/bin/env python3
"""Save the Oversalted Soup — make.fun entry.

Craft notes
-----------
The honest rescue is dilution, not folklore: a potato does not pull
salt out of a pot in any amount that matters, and sugar or acid only
mask it. So the plan's first move removes 1.5 litres of the salty
broth itself (frozen as seasoned stock, so nothing is wasted — the
brief weighs waste), replaces it with unsalted water and bland bulk,
and only then rebalances with acid and fat. Every step carries a
real amount and the clock fits the twenty minutes: ten of simmering,
the rest ladling and tasting.

The closing line says why, in the order the physics works: cut the
salt itself first, rebalance what is left second.
"""

import os
import stat
from pathlib import Path

LIMIT = 780  # gate: entry.txt is 1 to 780 characters
WORD_LIMIT = 120  # brief: at most 120 words

TEXT = """1. Stop simmering and taste once. For a 4-litre pot, ladle 1.5 litres of broth into a jug; freeze it as seasoned stock, do not bin it.
2. Top the pot up with 1.5 litres unsalted water. Stir in 400g drained unsalted beans or frozen peas plus one diced potato; simmer 10 minutes.
3. Add 2 teaspoons lemon juice or vinegar, 1 tablespoon olive oil, black pepper and fresh herbs. Taste; add one more teaspoon of acid only if still harsh.
4. Serve over unsalted rice or with plain bread, never a salted garnish.
Why it works: removing salty broth and diluting cuts the salt itself; acid, fat and bland bulk only rebalance what remains."""


def validate(text: str) -> str:
    """Return text unchanged, or raise if it breaks the gate or brief."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} chars; limit is {LIMIT}")
    words = len(text.split())
    if words > WORD_LIMIT:
        raise ValueError(f"entry text is {words} words; limit is {WORD_LIMIT}")
    for part in ("1.", "2.", "3.", "4.", "Why it works:"):
        if part not in text:
            raise ValueError(f"missing required part: {part}")
    # The brief also forbids brands and links, and the steps must
    # run in order so the plan can be followed under stress.
    if "http" in text or "www." in text:
        raise ValueError("entry text must carry no links")
    positions = [text.index(f"{n}.") for n in (1, 2, 3, 4)]
    if positions != sorted(positions):
        raise ValueError("numbered steps must appear in order")
    return text


def output_dir() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output.

    Falls back to a local ``output/`` folder next to this file when
    /output is not writable (a plain local run outside the harness).
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    # Deterministic bytes: UTF-8, no trailing newline, mode 0644.
    target.write_bytes(text.encode("utf-8"))
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(text)
    print(f"\n[{len(text)} characters, limit {LIMIT}; "
          f"{len(text.split())} words, limit {WORD_LIMIT}]")


if __name__ == "__main__":
    main()
