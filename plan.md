# Implementation Plan — One Packet, One Genius Upgrade

## 1. Goal, Judging Criteria, and Fixed Sentence

### Goal
Build `main.py` at the root of `/home/mika/workspace/vivlos/misc/makefun/entry-noodles` for the make.fun bounty **`u-bryanphan-one-packet-one-genius-upgrade-2ed9c040`** ("One Packet, One Genius Upgrade"). When executed under the grader command (`python3 -P -s /bot/main.py`, Python 3.13, stdlib only), `main.py` validates and writes one fixed 153-character English sentence naming the single best real-world instant-noodle upgrade to `/output/entry.txt` (overridable via `MAKEFUN_OUTPUT_DIR`) as UTF-8 bytes with no trailing newline.

### Gate Paragraph (quoted verbatim from `../u-bryanphan-one-packet-one-genius-upgrade-2ed9c040-kit/RULES.txt`)

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 180 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Judge Brief (quoted verbatim from `../u-bryanphan-one-packet-one-genius-upgrade-2ed9c040-kit/RULES.txt`)

> You are a chef and food writer who has eaten a thousand bowls of instant noodles and knows exactly what one clever upgrade can do. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, and the winning sentence printed on the sponsor's kitchen wall.
>
> Each one is a single sentence of at most 180 characters describing the single best real-world upgrade that turns a packet of instant noodles into a restaurant-grade bowl. You will be shown two sentences, Entry A and Entry B. Pick the sentence that makes the bowl sound most delicious and most worth cooking tonight.
>
> Weigh them on these, most important first:
> 1. It is one sentence, at most 180 characters, describing the single best upgrade to a packet of instant noodles and making the bowl sound mouth-watering; a sentence about anything else loses to any sentence about an instant noodle upgrade.
> 2. It makes the bowl genuinely delicious to imagine, naming real tastes, textures and smells a chef would recognise rather than vague praise.
> 3. The upgrade is real and practical for an ordinary home cook, one or two cheap steps rather than a full restaurant kitchen.
> 4. It show the upgrade in concrete sensory detail instead of naming it in the abstract.
> 5. It is written in clear, correct English with no wasted words.
>
> The upgrade should be a real ingredient or a simple kitchen technique, not a joke or an invented product. Length for its own sake does not count.
>
> Two sentences differ clearly in how delicious and how practical they sound. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

### Grader & Transcript Constraints (from `RULES.txt`)
- Grader executes `python3 -P -s /bot/main.py` on Python 3.13 (`-P` omits the script's directory from `sys.path`; `-s` omits user site-packages). `main.py` must therefore use Python 3 stdlib only with no local module imports.
- Everything the entry runs must live in the repository at the submitted commit; no network calls, external files, or environment secrets.
- Transcript gate `thinking_revised` requires `min_file_writes 2`: `main.py` should receive its final content across at least two separate assistant write/edit turns (see Steps 2 and 3 below).

### Fixed Sentence (Immutable — Byte for Byte)

```text
Crack an egg into the simmering broth, cover for two minutes, then break the yolk into the noodles for a golden, silky sauce that clings to every strand.
```

| Metric | Exact Required Value |
| --- | --- |
| Character count | `153` |
| Byte count (UTF-8) | `153` |
| Punctuation | 3 commas (`,`), 1 full stop (`.`), 0 newlines |
| Last byte | `0x2e` (`.`) — **no trailing newline** |
| SHA-256 | `0921a8118dfa2a41bf6c89dcef3707f5e727be810614ea12465bf9aaff59162c` |

Never rewrite, reword, re-punctuate, trim, pad, or extend this sentence.

---

## 2. Exact Files Allowed and Forbidden

Repository root: `/home/mika/workspace/vivlos/misc/makefun/entry-noodles`

### Allowed to Touch in Execution Phase
- `main.py` — create and refine the entry program.
- `plan.md` — commit as planned (only edit if strictly necessary for execution notes, never altering the fixed sentence or forbidden-file rules).
- `out/entry.txt` — ephemeral local verification output only (already ignored by `.gitignore`; must never be staged or committed).

### Strictly Forbidden to Touch
Do not create, edit, rename, or delete any of the following:
- `LICENSE`
- `README.md`
- `.gitignore`
- `.makefun/owner.json`
- `../u-bryanphan-one-packet-one-genius-upgrade-2ed9c040-kit/RULES.txt`
- Anything outside `/home/mika/workspace/vivlos/misc/makefun/entry-noodles`

---

## 3. Ordered Execution Steps

### Step 1 — Verify Starting Repository State
Run `git status --short` and `git log --oneline -n 3` inside `/home/mika/workspace/vivlos/misc/makefun/entry-noodles`. Confirm `HEAD` is `7745293` (`chore: license, owner wallet and readme badges`), `plan.md` is present at the repository root, and none of the forbidden files are modified.

### Step 2 — Create Initial `main.py` (First Authoring Pass)
Write `main.py` at the repository root with:
- Python 3 stdlib imports only: `hashlib`, `os`, `from pathlib import Path`.
- Module-level constants:
  - `NOODLE_SENTENCE` holding the exact 153-character fixed sentence as a single string literal.
  - `CHAR_LIMITS: tuple[int, int] = (1, 180)`
  - `OUTPUT_FILENAME = "entry.txt"`
- Core `build_entry(text: str | None = None) -> str`, `write_entry(out_dir: str | Path) -> Path`, `main() -> None`, and `if __name__ == "__main__": main()`.

Smoke-test it with:
```bash
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```

### Step 3 — Refine `main.py` to Exact Final Shape (Second Authoring Pass)
In a separate assistant turn (which also satisfies `thinking_revised` `min_file_writes 2`), edit `main.py` so its complete final contents match the exact target implementation below:
- Module docstring plus docstrings on `build_entry`, `write_entry`, and `main`.
- `build_entry(text: str | None = None) -> str` validates in order:
  1. Defaults `value = NOODLE_SENTENCE if text is None else text`.
  2. `isinstance(value, str)` -> else `raise SystemExit(...)`.
  3. UTF-8 encodability via `value.encode("utf-8")` catching `UnicodeEncodeError` -> `raise SystemExit(...)`.
  4. Single line (no newline characters: `"\n" in value or "\r" in value or (value != "" and value.splitlines() != [value])`) -> `raise SystemExit(...)`.
  5. Character count within `CHAR_LIMITS` (`1 <= len(value) <= 180`) -> else `raise SystemExit(...)`.
  6. Not whitespace-only (`not value.strip()`) -> `raise SystemExit(...)`.
  7. Returns `value` unchanged.
- `write_entry(out_dir: str | Path) -> Path` validates via `build_entry()`, creates `Path(out_dir)` with `mkdir(parents=True, exist_ok=True)`, writes `entry.encode("utf-8")` via `Path.write_bytes(...)` (guaranteeing no trailing newline), and returns the output `Path`.
- `main() -> None` reads `os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"`, calls `write_entry(out_dir)`, and when `os.environ.get("MAKEFUN_VERBOSE") == "1"` reads back the written file bytes and prints `chars`, `bytes`, and `sha256`.

#### Exact Target `main.py`

```python
"""Entry program for make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.

Writes the fixed single-sentence instant-noodle upgrade entry as UTF-8 bytes
without a trailing newline to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output/entry.txt``). Set ``MAKEFUN_VERBOSE=1`` to print character count,
byte count, and SHA-256 digest of the written file.
"""

import hashlib
import os
from pathlib import Path

NOODLE_SENTENCE = "Crack an egg into the simmering broth, cover for two minutes, then break the yolk into the noodles for a golden, silky sauce that clings to every strand."
CHAR_LIMITS: tuple[int, int] = (1, 180)
OUTPUT_FILENAME = "entry.txt"


def build_entry(text: str | None = None) -> str:
    """Validate and return the competition entry sentence.

    Defaults to ``NOODLE_SENTENCE`` when ``text`` is ``None``. Enforces that the
    entry is a ``str``, valid UTF-8, a single line with no newline characters,
    within ``CHAR_LIMITS`` inclusive, and not whitespace-only. Raises
    ``SystemExit`` with a descriptive message if any gate check fails.
    """
    value = NOODLE_SENTENCE if text is None else text

    if not isinstance(value, str):
        raise SystemExit(f"Gate failed: entry must be str, got {type(value).__name__}.")

    try:
        value.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Gate failed: entry is not valid UTF-8 ({exc}).") from exc

    if "\n" in value or "\r" in value or (value != "" and value.splitlines() != [value]):
        raise SystemExit("Gate failed: entry must be a single line with no newline characters.")

    min_chars, max_chars = CHAR_LIMITS
    if not (min_chars <= len(value) <= max_chars):
        raise SystemExit(
            f"Gate failed: entry length {len(value)} is outside {min_chars}..{max_chars} characters."
        )

    if not value.strip():
        raise SystemExit("Gate failed: entry must not be whitespace-only.")

    return value


def write_entry(out_dir: str | Path) -> Path:
    """Create ``out_dir`` if needed and write ``entry.txt`` as UTF-8 bytes without a trailing newline."""
    entry = build_entry()
    payload = entry.encode("utf-8")
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    output_path = target_dir / OUTPUT_FILENAME
    output_path.write_bytes(payload)
    return output_path


def main() -> None:
    """Read environment settings, write the entry file, and optionally print diagnostics."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        raw = output_path.read_bytes()
        text = raw.decode("utf-8")
        digest = hashlib.sha256(raw).hexdigest()
        print(f"chars={len(text)} bytes={len(raw)} sha256={digest}")


if __name__ == "__main__":
    main()
```

### Step 4 — Run All Verification Checks
Run every verification command listed in Section 4 below. Do not proceed to committing until every command exits 0 and matches every required number and digest.

### Step 5 — Make the Two Commits (`plan`, then `feat`)
Stage files explicitly by name (never `git add -A` or `git add .`) so `out/` or unintended files are never committed:

1. **Plan commit**:
   ```bash
   git add plan.md
   git commit -m "plan: add implementation plan for one-packet-upgrade entry"
   ```
2. **Feat commit**:
   ```bash
   git add main.py
   git commit -m "feat: add instant-noodle upgrade entry generator"
   ```

### Step 6 — Final Repository Audit
Verify working tree cleanliness and confirm only `plan.md` and `main.py` changed since `7745293`:
```bash
git status --short
git log --stat -n 3
git diff --name-only 7745293..HEAD
```

---

## 4. Definition of Done & Verification Commands

All checks below must pass from `/home/mika/workspace/vivlos/misc/makefun/entry-noodles`.

### 4.1 Primary Execution (Grader Flags + Verbose Output)
```bash
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```
Must exit `0`, write `out/entry.txt`, and print:
```text
chars=153 bytes=153 sha256=0921a8118dfa2a41bf6c89dcef3707f5e727be810614ea12465bf9aaff59162c
```

### 4.2 Output File Integrity (Exact Chars, Bytes, SHA-256, No Trailing Newline)
```bash
python3 -P -s -c '
import hashlib, pathlib

expected = "Crack an egg into the simmering broth, cover for two minutes, then break the yolk into the noodles for a golden, silky sauce that clings to every strand."
expected_sha256 = "0921a8118dfa2a41bf6c89dcef3707f5e727be810614ea12465bf9aaff59162c"

p = pathlib.Path("out/entry.txt")
raw = p.read_bytes()
text = raw.decode("utf-8")

assert text == expected, f"text mismatch: {text!r}"
assert len(text) == 153, f"expected 153 chars, got {len(text)}"
assert len(raw) == 153, f"expected 153 bytes, got {len(raw)}"
assert hashlib.sha256(raw).hexdigest() == expected_sha256
assert not raw.endswith((b"\n", b"\r")), "file must not have a trailing newline"
assert raw.endswith(b"."), "file must end with a period"
assert text.count(",") == 3 and text.count(".") == 1
print("OK: out/entry.txt matches exact bytes, length, punctuation, and sha256")
'
```
Cross-check with standard coreutils:
```bash
sha256sum out/entry.txt
wc -c out/entry.txt
```
Required values:
- `sha256sum out/entry.txt` -> `0921a8118dfa2a41bf6c89dcef3707f5e727be810614ea12465bf9aaff59162c  out/entry.txt`
- `wc -c out/entry.txt` -> `153 out/entry.txt`

### 4.3 Gate Validation Negative & Positive Tests
Note: `-P` removes `""` from `sys.path`, so the test snippet explicitly inserts `"."` before importing `main`.
```bash
python3 -P -s -c '
import sys
sys.path.insert(0, ".")
import main

invalid_cases = [
    ("empty", ""),
    ("whitespace_only", "   \t  "),
    ("too_long_181", "a" * 181),
    ("embedded_lf", "line one\nline two"),
    ("trailing_lf", "single line\n"),
    ("embedded_cr", "line one\rline two"),
    ("unicode_line_sep", "line one\u2028line two"),
    ("non_str_int", 123),
    ("non_str_bytes", b"bytes"),
    ("invalid_utf8_surrogate", "\ud800"),
]

for name, bad_value in invalid_cases:
    try:
        main.build_entry(bad_value)
    except SystemExit as exc:
        assert exc.code not in (None, 0), f"{name}: SystemExit must carry a failure message"
    else:
        raise AssertionError(f"{name}: expected SystemExit, got return value")

valid = main.build_entry()
assert valid == main.NOODLE_SENTENCE
assert len(valid) == 153
assert main.build_entry("x" * 180) == "x" * 180
print("OK: all gate validation tests passed")
'
```

### 4.4 Commit & File-Scope Verification
```bash
git status --short
git diff --name-only 7745293..HEAD | sort
```
Required results:
- `git status --short` produces empty output (clean working tree; `out/` ignored by `.gitignore`).
- `git diff --name-only 7745293..HEAD | sort` outputs **only**:
  ```text
  main.py
  plan.md
  ```
- `git log --oneline -n 3` shows:
  1. `feat: ...` (top / `HEAD`)
  2. `plan: ...`
  3. `7745293 chore: license, owner wallet and readme badges`

---

## 5. Risks and Fallback

1. **Sentence alteration (highest risk)**: The fixed sentence must remain byte-for-byte identical (`153` chars, `153` bytes, sha256 `0921a8118dfa2a41bf6c89dcef3707f5e727be810614ea12465bf9aaff59162c`). **Fallback**: If any length, punctuation, trailing-newline, or SHA-256 check fails, fix `main.py` (check for a transcription typo in `NOODLE_SENTENCE` or file-writing bug) — **never** rewrite, reword, or adjust the sentence text.
2. **Failed gate check**: If a negative test fails to raise `SystemExit`, **always** fix it by validating more strictly inside `build_entry` — never relax `CHAR_LIMITS`, silently `.strip()` input, or replace `SystemExit` with a warning.
3. **Accidental trailing newline**: Using `print(..., file=f)` or `echo` appends `\n` (`154` bytes, wrong SHA-256). **Fallback**: Always write via `Path.write_bytes(entry.encode("utf-8"))` and confirm `out/entry.txt` ends with `b"."`.
4. **Grader `-P -s` import failure**: Because the grader runs `python3 -P -s /bot/main.py`, importing any helper module beside `main.py` or any third-party package fails with `ModuleNotFoundError`. **Fallback**: Keep `main.py` self-contained with only stdlib imports (`hashlib`, `os`, `pathlib`).
5. **Empty `MAKEFUN_OUTPUT_DIR` env var**: Using `os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")` alone breaks if `MAKEFUN_OUTPUT_DIR=""`. **Fallback**: Always use `os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"`.
6. **Touching forbidden files or committing `out/`**: Running `git add -A` or editing `README.md` / `.gitignore` violates bounty rules. **Fallback**: Stage only `plan.md` then `main.py` by explicit filename; if a forbidden file is accidentally touched, restore it immediately with `git checkout -- <file>`.
7. **Single-write transcript gate (`thinking_revised`)**: Writing `main.py` once and never revising it fails `min_file_writes 2`. **Fallback**: Keep Steps 2 and 3 as two distinct assistant turns that write/edit `main.py`.
