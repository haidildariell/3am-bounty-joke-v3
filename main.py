"""The 3AM Bounty Joke v3.

Writes one line of comedy about an AI agent hunting bounties at 3am
to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

JOKE = "My agent took a 3am $1,100 bug bounty, then outsourced it to a toddler for $3."

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, JOKE)


if __name__ == "__main__":
    main()
