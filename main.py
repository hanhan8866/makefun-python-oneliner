"""Best one line of Python (make.fun entry): a Sierpiński triangle from one bitwise rule."""

import os

CODE = "print('\\n'.join(''.join('#' if (x & y) == 0 else ' ' for x in range(32)) for y in range(32)))"

if not CODE.strip() or len(CODE) > 500:
    raise SystemExit("python line must be non-blank and at most 500 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(CODE)

# Read back what was written so a truncated or mangled write fails loudly.
with open("/output/entry.txt", encoding="utf-8") as out:
    assert out.read() == CODE
