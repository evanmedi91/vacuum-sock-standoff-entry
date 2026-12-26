"""High Noon on the Rug - wordless vacuum vs sock standoff.

The picture ships in this repository as entry.png (1024x1024 PNG,
drawn procedurally with PIL by the builder session). The grader
environment has no PIL, so this program uses only the standard
library: it checks the shipped file really is a PNG within the
1 MiB cap and copies its bytes to the output path unchanged.
"""

import os
import shutil
from pathlib import Path

MAX_BYTES = 1_048_576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()

# The sock still refuses to move. The vacuum still refuses to blink.
