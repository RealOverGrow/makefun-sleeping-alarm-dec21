"""Write the one-line entry to $OUTPUT_DIR/entry.txt (default /output)."""

import os

LINE = (
    "2 AM, fourth opening: he ate shredded cheese by the handful, "
    "whispered 'raccoon,' slept through his 6:30 alarm, and blamed me at work."
)


def main():
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert LINE.strip()
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
