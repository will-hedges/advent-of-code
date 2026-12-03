#!/usr/bin/env python3
# day_02_fulminating_farmland.py - https://adventofcode.com/2026/day/2

from collections import Counter
from utils import get_current_file_aocd


def calculate_distance_traveled(program):
    dist = 0
    waypoints = str("roygbv" * len(program))[1:]

    for color in program:
        idx = waypoints.index(color)
        dist += idx + 1
        waypoints = waypoints[idx + 1 :]

    return dist


def main():
    example_program, input_program = get_current_file_aocd()

    for program in (example_program, input_program):
        part_one = calculate_distance_traveled(program)
        print(part_one)

    for program in (example_program, input_program):
        counter = Counter(program)
        new_program = ""
        for wp in "rvbgyo":
            new_program += wp * counter[wp]

        part_two = calculate_distance_traveled(new_program)
        print(part_two)

    return


if __name__ == "__main__":
    main()
