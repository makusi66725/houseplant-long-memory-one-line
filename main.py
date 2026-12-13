"""The Houseplant's Long Memory.

Writes one line (119 characters), the note a neglected houseplant leaves
for the person who forgot to water it, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``.

The courtesy does the accusing: "No hurry, truly" is polite on the surface
and cutting underneath, because the plant has clearly been keeping time.
Its one concrete detail is not the usual drooping leaf but the watering can
itself, sitting untouched beside cracked soil for so long that the plant
has started treating the can as a fellow houseplant. The line never
explains itself; the long memory is the joke and the receipt at once.

The program is deterministic: every run writes the exact same bytes.
It uses only the Python standard library, makes no network calls, and
holds no secrets.
"""

import os

LINE = (
    "No hurry, truly — the watering can has sat beside my cracked soil "
    "so long I've started calling it the other houseplant."
)

# The gate reads the whole file as text: 1-200 characters, not only
# whitespace, one line, no links, no lists, no explanation.
assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert LINE.strip(), "line must not be only whitespace"
assert LINE == LINE.strip(), "line must hold no leading or trailing whitespace"
assert LINE.endswith("."), "line must end as a complete sentence"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
assert all(ord(ch) >= 32 for ch in LINE), (
    "line must hold no control characters"
)
# A note, not a link or a list: the judge reads the line alone.
assert "http" not in LINE and "www." not in LINE, "line must hold no link"
assert not LINE.startswith(("-", "*", "#")), "line must not open as a list"
# The plant's own evidence: the polite dismissal, the untouched watering
# can, and the cracked soil it has been sitting beside.
for _evidence in ("No hurry, truly", "watering can", "cracked soil",
                  "other houseplant"):
    assert _evidence in LINE, f"line is missing its {_evidence} evidence"


def main() -> None:
    """Write LINE to ``$MAKEFUN_OUTPUT_DIR/entry.txt``."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the gate reads the file, not the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line"
    print(f"{len(LINE)} chars, {len(LINE.encode('utf-8'))} bytes: {LINE}")


if __name__ == "__main__":
    main()
