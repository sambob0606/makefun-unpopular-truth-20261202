# SPDX-License-Identifier: MIT
import os

SENTENCE = "Nobody wants the truth; they want their opinion handed back with better lighting."


def main():
    if not (1 <= len(SENTENCE) <= 200) or not SENTENCE.strip():
        raise SystemExit("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
