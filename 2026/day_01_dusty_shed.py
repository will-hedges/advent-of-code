#!/usr/bin/env python3
# day_01_dusty_shed.py - https://adventofcode.com/2026/day/1

from collections import Counter
from math import prod

from utils import get_current_file_aocd


def multiply_ids(ids):
    return prod(tup[0] for tup in ids)


def main():
    data = get_current_file_aocd(example=True)
    data = [int(x) for x in data.split()]

    counter = Counter(data)

    part_one = counter.most_common(3)
    part_one = multiply_ids(part_one)
    print(part_one)

    part_two = counter.most_common()[-3:]
    part_two = multiply_ids(part_two)
    print(part_two)

    return


if __name__ == "__main__":
    main()
