"""Emit the prices-nobody call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin's scarcity model prices $847,000; "
    "AI prices nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Model priced, prices nobody.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
