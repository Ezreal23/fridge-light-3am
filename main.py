#!/usr/bin/env python3
"""Write the fridge-light one-liner to entry.txt and validate it."""

import os
from pathlib import Path

LINE = (
    "I saw you eat Maya's last cold sesame noodles at 3 a.m., whispering "
    "'just making room,' knowing you'll blame Dad at breakfast—then you "
    "put the empty tub back."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    path.write_bytes((LINE + "\n").encode("utf-8"))

    raw = path.read_bytes()
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert text.endswith("\n") and not text.endswith("\n\n"), "one trailing newline"
    body = text[:-1]
    assert "\n" not in body and "\r" not in body, "single line only"
    assert 1 <= len(body) <= 160, f"length {len(body)} outside 1-160"
    assert body == LINE
    print(body)
    print(f"OK: {len(body)} characters, written to {path}")


if __name__ == "__main__":
    main()
