"""Toddler's One-Line Negotiation — entry for make.fun.

Writes one toddler negotiation line (<= 120 characters) to
/output/entry.txt, as the competition harness requires, and also
prints it for local runs.
"""

import os

LINE = "Five more minutes is not a lot — it's just one minute wearing a bigger coat."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
