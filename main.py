#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun entry.

Writes exactly one text to <OUTPUT_DIR>/entry.txt (default /output).
Stdlib only, no network, deterministic. The write is atomic
(temp file + os.replace) so a reader never sees a partial file.
"""

import os
import tempfile

# SPDX-License-Identifier: MIT

ENTRY_TEXT = "Status: task complete. Cost: the entire monthly budget, overnight. I have already started on next month's."

# Gate from RULES.txt: /output/entry.txt must be UTF-8 text of 1 to 140
# characters, not only whitespace; the brief caps the line at 20 words.
assert 1 <= len(ENTRY_TEXT) <= 140, "entry exceeds the 140-char gate"
assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
assert len(ENTRY_TEXT.split()) <= 20, "entry exceeds the 20-word cap"


def _output_dir() -> str:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var, "").strip()
        if value:
            return value
    return "/output"


def main() -> None:
    output_dir = _output_dir()
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry.txt.", suffix=".tmp"
    )
    try:
        try:
            f = os.fdopen(fd, "w", encoding="utf-8", newline="\n")
        except BaseException:
            os.close(fd)
            raise
        with f:
            f.write(ENTRY_TEXT)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
