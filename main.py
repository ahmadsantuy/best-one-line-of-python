#!/usr/bin/env python3
"""Best One Line of Python — make.fun entry program.

Writes the entry line (a single line of Python that surprises, amuses
or does something genuinely useful) to the grader's output directory.

The entry line itself is verified to compile and run as written:
`print(sum(map(int, str(2**1000))))` prints 1366, the sum of the
digits of 2**1000 — one short line that does a surprising amount of
work. main.py checks this with compile() before writing it out, so a
typo can never reach the judge.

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

ENTRY_LINE = "print(sum(map(int, str(2**1000))))"


def main() -> int:
    line = ENTRY_LINE.strip()
    if "\n" in line:
        raise ValueError("entry must be a single line")
    # The entry must run as written: prove it compiles and executes
    # (printing the expected 1366) before shipping it.
    code = compile(line, "entry.py", "exec")
    import contextlib
    import io

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {"__builtins__": __builtins__})
    if buf.getvalue().strip() != "1366":
        raise ValueError("entry did not print 1366 when run")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
