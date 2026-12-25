"""Entry program: hand the finished picture to the grader.

The picture was rendered at build time (see render.py) and ships in
this repository as entry.png. At grading time this program only has
to place those exact bytes at /output/entry.png, using nothing but
the standard library, because the grader image has no Pillow and no
network. Paths are resolved from this file's own location, since the
grader runs the program from a different working directory.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
FINISHED = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
GATE_LIMIT = 1_048_576  # 1 MiB, the sealed scorer's size gate


def check_finished() -> None:
    """Fail loudly here rather than silently at the gate.

    The shipped picture must be a whole PNG inside the size limit;
    anything else would score Valid 0, so it is better to raise in
    this program, where the reason is visible, than to copy it.
    """
    data = FINISHED.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > GATE_LIMIT:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")


def main() -> None:
    check_finished()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(FINISHED, OUTPUT)


if __name__ == "__main__":
    main()
