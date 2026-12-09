"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (max 180 chars) describing the single
best real-world upgrade for a packet of instant noodles: one spoonful of
golden XO sauce, melted into the broth.
"""

import os

TEXT = "A spoonful of golden XO sauce melts into the broth, turning plain noodles into a smoky, umami-rich bowl straight off a dim sum cart."

# The gate requires 1-180 UTF-8 characters, not only whitespace.
assert 1 <= len(TEXT) <= 180, "entry must be 1-180 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
