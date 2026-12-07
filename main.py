#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry program (v2).

Writes the entry line (a single line of Python that surprises, amuses
or does something genuinely useful) to the grader's output directory.

The entry line itself is verified to compile and run as written:
`print(1-__import__('math').prod((365-i)/365 for i in range(23)))`
prints 0.5072972343239857 — the birthday paradox: in a room of just
23 people there is already a better-than-even chance two of them share
a birthday. One short line that delivers a famous counterintuitive
truth a reader can reuse for any group size. main.py checks this with
compile() before writing it out, so a typo can never reach the judge.

Why a new line (v2): the v1 line `print(sum(map(int, str(2**1000))))`
was byte-identical to an entry another account submitted earlier, so
the board lists that earlier entry and ours was never judged. This v2
line is a genuinely different program.

Grader contract (verified from the competition requirements endpoint):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
and RULES.txt confirm the program writes one text to /output/entry.txt,
and the sealed scorer checks that file is UTF-8 text of 1 to 500 characters.
"""

import os
import stat

ENTRY_LINE = "print(1-__import__('math').prod((365-i)/365 for i in range(23)))"
# Birthday paradox: P(shared birthday among 23 people).
EXPECTED = 0.5072972343239857


def main() -> int:
    line = ENTRY_LINE.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    # The entry must run as written: prove it compiles and executes
    # (printing the expected birthday-paradox probability) before
    # shipping it.
    code = compile(line, "entry.py", "exec")
    import contextlib
    import io

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {"__builtins__": __builtins__})
    got = float(buf.getvalue().strip())
    if abs(got - EXPECTED) > 1e-12:
        raise ValueError(f"entry printed {got}, expected {EXPECTED}")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Byte-exact check: file size must equal the UTF-8 byte length of
    # the line plus its newline (len() would miscount non-ASCII text).
    expected_size = len((line + "\n").encode("utf-8"))
    if os.path.getsize(path) != expected_size:
        raise ValueError("entry.txt size mismatch")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
