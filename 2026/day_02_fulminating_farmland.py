#!/usr/bin/env python3
# day_02_fulminating_farmland.py - https://adventofcode.com/2026/day/2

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
    program = get_current_file_aocd()

    part_one = calculate_distance_traveled(program)
    print(part_one)

    return


if __name__ == "__main__":
    main()
