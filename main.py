"""Best one line of Python (make.fun entry): FizzBuzz as a single expression."""

import os

CODE = "print('\\n'.join('Fizz' * (i % 3 == 0) + 'Buzz' * (i % 5 == 0) or str(i) for i in range(1, 101)))"

if not CODE.strip() or len(CODE) > 500:
    raise SystemExit("python line must be non-blank and at most 500 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as out:
    out.write(CODE)

# Read back what was written so a truncated or mangled write fails loudly.
with open("/output/entry.txt", encoding="utf-8") as out:
    assert out.read() == CODE
