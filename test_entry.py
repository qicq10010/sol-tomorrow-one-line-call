"""Check the SOL Tomorrow entry program.

Runs main.py twice into fresh temporary directories and requires both
runs to write exactly the entry sentence, with nothing else in the
output directory and no trailing newline.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROGRAM = HERE / "main.py"

WANT = (
    "SOL closes Dec 11 at $62.80 as validators re-stake stake unlocked "
    "at the epoch boundary rather than selling, draining exchange "
    "supply and lifting spot bids."
)


def single_run(folder):
    """Run main.py once with ENTRY_OUTPUT_DIR=folder; return entry bytes."""
    env = dict(os.environ, ENTRY_OUTPUT_DIR=str(folder))
    done = subprocess.run(
        [sys.executable, str(PROGRAM)],
        env=env,
        cwd=str(HERE),
        capture_output=True,
        text=True,
    )
    if done.returncode != 0:
        raise AssertionError("main.py exited %d: %s" % (done.returncode, done.stderr))
    entries = sorted(Path(folder).iterdir())
    if entries != [Path(folder) / "entry.txt"]:
        raise AssertionError("output dir holds %r" % entries)
    return (Path(folder) / "entry.txt").read_bytes()


def check():
    with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as two:
        first = single_run(one)
        second = single_run(two)
    if first != second:
        raise AssertionError("two runs wrote different bytes")
    if first != WANT.encode("utf-8"):
        raise AssertionError("output is not the entry sentence")
    if first.endswith(b"\n"):
        raise AssertionError("output ends with a newline")
    if not (1 <= len(first.decode("utf-8")) <= 160):
        raise AssertionError("length outside 1-160")
    print("PASS: two runs, %d chars each, byte-identical" % len(WANT))


if __name__ == "__main__":
    check()
