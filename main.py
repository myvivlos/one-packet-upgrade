"""Entry program for make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.

Writes the fixed single-sentence instant-noodle upgrade entry as UTF-8 bytes
without a trailing newline to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default
``/output/entry.txt``). Set ``MAKEFUN_VERBOSE=1`` to print character count,
byte count, and SHA-256 digest of the written file. Set ``MAKEFUN_VERIFY=1``
to re-read the written file and check its SHA-256 digest against
``EXPECTED_SHA256``.
"""

import hashlib
import os
from pathlib import Path

NOODLE_SENTENCE = "Crack an egg into the simmering broth, cover for two minutes, then break the yolk into the noodles for a golden, silky sauce that clings to every strand."
CHAR_LIMITS: tuple[int, int] = (1, 180)
OUTPUT_FILENAME = "entry.txt"
EXPECTED_SHA256 = "0921a8118dfa2a41bf6c89dcef3707f5e727be810614ea12465bf9aaff59162c"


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
    """Read environment settings, write the entry file, and optionally verify or print diagnostics."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)
    verify = os.environ.get("MAKEFUN_VERIFY") == "1"
    verbose = os.environ.get("MAKEFUN_VERBOSE") == "1"
    if verify or verbose:
        raw = output_path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if verify and digest != EXPECTED_SHA256:
            raise SystemExit(
                f"Verification failed: expected sha256 {EXPECTED_SHA256}, got {digest}."
            )
        if verbose:
            text = raw.decode("utf-8")
            print(f"chars={len(text)} bytes={len(raw)} sha256={digest}")


if __name__ == "__main__":
    main()
