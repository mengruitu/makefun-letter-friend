import os
from pathlib import Path


LETTER = """Hey,

The first time I messed up with crypto, I kept opening the app like the number might change. I wanted to make another trade just to feel like I was fixing it. I'm glad I waited till morning.

Want me to bring dinner? You can tell me the whole thing, or we can just eat.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
