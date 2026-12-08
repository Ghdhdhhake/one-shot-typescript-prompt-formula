# one-shot-typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/ghdhdhhake/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/ghdhdhhake/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

TS-1SHOT: a paste-once prompt formula that hands an AI coding agent a pinned TypeScript stack, a signature-first contract, a ban on every type escape hatch, and a proof-or-not-shipped gate — reusable on any project through three fill-in slots and CLI/library swaps.

## The entry

```text
TS-1SHOT — paste, fill <slots>, send once.
ROLE: senior TypeScript engineer shipping <APP>. No questions, options or TODOs; finished code only.
STACK: TS 5, strict:true, ES2022, NodeNext; deps only from <ALLOWED_DEPS> (default: none).
CONTRACT: restate <FEATURES> as exact signatures first (interfaces, functions, error classes); match verbatim — never rename or widen a type to fit code.
NO ESCAPES: no any, as-casts, !, @ts-ignore, empty catch. Failures throw a named Error subclass or return Result<T,E>; nothing swallowed, no console.log left.
BUILD: all features in full; small files, named exports only.
PROVE: Vitest per public function (happy, boundary, failure); then tsc --noEmit, eslint 0 warnings, full suite — fix, rerun till green; never weaken a test.
PROOF: end with commands run, tallies (0 errors, 0 warnings, N/N tests), each feature mapped to its test. No proof, not shipped.
SWAP: CLI → assert spawned stdout; library → compile-only snippet per export.
```

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes the formula to `entry.txt` in the output directory and prints it.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=xyy46f9d&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
