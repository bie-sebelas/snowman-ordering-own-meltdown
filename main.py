"""Ordering His Own Meltdown.

One image entry: a snowman queues in a warm cafe behind two customers,
dollar bill in twig hand, meltwater puddle spreading under him, under a
big HOT COFFEE sign. The joke is the wait itself: every minute in line
costs him a little more of himself, and he is still politely holding
his place for the one drink that could finish the job.

The program copies the finished 1024x1024 picture next to it to the
output path the bounty gate reads.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    if not source.is_file() or source.stat().st_size == 0:
        raise SystemExit("entry.jpg is missing or empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
