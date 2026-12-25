"""Build-time render for the cat-mug entry.

The judge gate wants a 1024x1024 PNG or JPEG of at most 1 MiB at
/output/entry.png. The artwork itself is generated at build time and
kept beside this file as source.webp; this script only normalises it
into the finished entry.png that main.py copies at grading time.
Pillow is used here, at build time only, never at runtime.
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source.webp"
FINISHED = HERE / "entry.png"
SIZE = (1024, 1024)


GATE_LIMIT = 1_048_576  # 1 MiB, the sealed scorer's size gate


def render() -> Path:
    """Convert the generated artwork into the finished square PNG.

    A straight RGB PNG of this picture lands over the 1 MiB gate, so
    the finished file is palette-quantised instead: 256 colours with
    dithering keeps the fur, the mint background and the coffee spill
    looking glossy while bringing the file comfortably under the
    limit. The colour count steps down only if a future source ever
    needs it, and the render refuses to finish over the gate.
    """
    with Image.open(SOURCE) as image:
        square = image.convert("RGB").resize(SIZE, Image.LANCZOS)
        for colours in (256, 224, 192, 160):
            palette = square.quantize(
                colors=colours,
                method=Image.MEDIANCUT,
                dither=Image.FLOYDSTEINBERG,
            )
            palette.save(FINISHED, format="PNG", optimize=True)
            if FINISHED.stat().st_size <= GATE_LIMIT:
                return FINISHED
    raise SystemExit("entry.png still over the 1 MiB gate after quantising")


if __name__ == "__main__":
    out = render()
    print(out, out.stat().st_size, "bytes")
