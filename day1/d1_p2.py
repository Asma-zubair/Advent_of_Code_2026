from collections import Counter
from math import prod
from pathlib import Path
from heapq import nsmallest


def solve():

    with open("Advent_of_Code_2026/day1/input.txt", "r") as f:
        ids = list(map(int, f.read().split()))

    frequency = Counter(ids)

    # Get the three least common IDs
    bottom_three = nsmallest(
        3,
        frequency,
        key=lambda id: frequency[id]
    )

    answer = prod(bottom_three)

    print(answer)


if __name__ == "__main__":
    solve()