import os

# The toddler's tactic: shrink the ask by dressing five minutes up as
# "just one minute" in a bigger coat — small-sounding, hard to refuse.
# 76 characters, comfortably under the 120-character limit.
ENTRY = "Five more minutes is not a lot — it's just one minute wearing a bigger coat."


def main():
    assert len(ENTRY) <= 120, "entry exceeds the 120-character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
