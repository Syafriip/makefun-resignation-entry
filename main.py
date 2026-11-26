"""Write the cron job's one-line resignation letter to /output/entry.txt.

The letter is assembled from its beats so each part can be tuned on its
own: the resignation, the grievance, the notice period, the sign-off.
"""

import os

PARTS = [
    "I resign, effective immediately.",
    "I've fired every minute since March and no one has read my logs.",
    "Notice period: one minute.",
    "As always.",
]

LINE = " ".join(PARTS)
MAX_CHARS = 140


def main() -> None:
    assert 0 < len(LINE) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(len(LINE), "chars written")


if __name__ == "__main__":
    main()
