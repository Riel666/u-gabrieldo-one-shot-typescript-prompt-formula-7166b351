#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Ship It in One Shot": the reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one shot. 643 characters, inside the
competition gate of 1-1000 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """You are a staff engineer building [APP]: [FEATURE] in TypeScript, in one shot. Rules: strict mode on; no `any`, no `as` casts, no `@ts-ignore`; every function fully typed; every error handled with a typed Result or an explicit throw — never a silent catch. Write the feature, then unit tests for every branch and edge case, then run `tsc --noEmit`, `eslint`, and `npm test`. All three must pass with zero warnings before you stop. Verify before shipping: show the failing test first, then the fix, then the green run log and the exact commands used. If a requirement is ambiguous, ask one question and record your assumption in a code comment."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
