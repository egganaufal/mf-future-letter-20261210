"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

LETTER = """Dear future me,

Remember copying a stranger's trade at 1:40 a.m. because he sounded sure. By dawn it fell and I sold — not because my reasons broke, but because I never had any. All night I asked the chat what to do. His conviction hadn't come with the coins.

So write why before you buy, in your own words. If you can't, you're not investing; you're borrowing courage at interest.

Buy slowly, in your own handwriting. I believe in that version of us.
— Me, who paid the tuition
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
