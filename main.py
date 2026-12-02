"""Adulthood, Reviewed in One Sentence — a one-sentence product review
of being an adult, for make.fun.

Writes the review to /output/entry.txt. Deterministic: the same
fixed text every run.
"""

import os

ENTRY = "One star: adulthood is a subscription I never signed up for, billed monthly in sleep, money, and a back that clicks."


def build_entry():
    """Return the review sentence."""
    return ENTRY


def write_entry():
    """Write the review to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    write_entry()
