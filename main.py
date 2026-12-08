#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

The contest asks for a reusable prompt formula: the text a developer
pastes to an AI coding agent to produce a clean, zero-bug TypeScript
app in a single pass. A senior staff engineer judge compares formulas
pairwise on, in order: the formula itself, concrete engineering
constraints (strict typing with no escape hatches, explicit error
handling, tests, a clean build and lint gate), a verification loop
with the proof the agent must show before calling the app shipped,
reusability across projects through placeholders and variants, and
plain economy — every line earning its place.

The formula below is built to that brief. It pins the stack, makes
the agent restate the feature contract as exact signatures before
coding, bans every TypeScript escape hatch by name, demands a test
per public function plus a green tsc/eslint/suite loop, and refuses
to call anything shipped without a PROOF block of commands and
tallies. Three <slots> (<APP>, <FEATURES>, <ALLOWED_DEPS>) carry it
from project to project, and a closing SWAP line adapts the proof
step for CLIs and libraries.

The sealed scorer only accepts 1 to 1000 characters of UTF-8 text,
so the assert below enforces that cap before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output) and prints it to stdout.
"""

import os

# Entry: the TS-1SHOT formula — inside the 1-1000 character gate.
ENTRY = (
    "TS-1SHOT — paste, fill <slots>, send once.\n"
    "ROLE: senior TypeScript engineer shipping <APP>. No questions, options or TODOs; finished code only.\n"
    "STACK: TS 5, strict:true, ES2022, NodeNext; deps only from <ALLOWED_DEPS> (default: none).\n"
    "CONTRACT: restate <FEATURES> as exact signatures first (interfaces, functions, error classes); match verbatim — never rename or widen a type to fit code.\n"
    "NO ESCAPES: no any, as-casts, !, @ts-ignore, empty catch. Failures throw a named Error subclass or return Result<T,E>; nothing swallowed, no console.log left.\n"
    "BUILD: all features in full; small files, named exports only.\n"
    "PROVE: Vitest per public function (happy, boundary, failure); then tsc --noEmit, eslint 0 warnings, full suite — fix, rerun till green; never weaken a test.\n"
    "PROOF: end with commands run, tallies (0 errors, 0 warnings, N/N tests), each feature mapped to its test. No proof, not shipped.\n"
    "SWAP: CLI → assert spawned stdout; library → compile-only snippet per export."
)


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert 0 < len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, outside the 1-1000 gate"
    assert ENTRY.strip(), "entry is only white space"
    # The judge weighs constraints and proof first: refuse to ship a
    # formula that lost one of its load-bearing sections to an edit.
    for section in ("ROLE:", "STACK:", "CONTRACT:", "NO ESCAPES:", "BUILD:", "PROVE:", "PROOF:", "SWAP:"):
        assert section in ENTRY, f"entry lost its {section} section"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
