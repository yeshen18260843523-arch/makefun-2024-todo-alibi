"""Seniority, but make it a comment."""

import os

ALIBI = "The 2024 TODO is our oldest employee — it has seniority, a parking spot, and feelings about being 'cleaned up' in Q4."


def seniority_review(line):
    words = line.split()
    if words[1] != "2024" or words[2] != "TODO":
        raise ValueError("the veteran TODO must be named up front")
    if line.index("seniority") > line.index("parking spot"):
        raise ValueError("seniority should outrank the parking spot")
    if "Q4" not in line:
        raise ValueError("the cleanup threat needs its quarter")
    if "—" not in line:
        raise ValueError("the em dash pause is part of the delivery")


def write_alibi():
    seniority_review(ALIBI)
    if not os.path.isdir("/output"):
        os.makedirs("/output")
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as out:
        out.write(ALIBI)


if __name__ == "__main__":
    write_alibi()
