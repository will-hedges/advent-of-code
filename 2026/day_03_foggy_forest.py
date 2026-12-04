#!/usr/bin/env python3
# day_03_foggy_forest. py - https://adventofcode.com/2026/day/3

from utils import get_current_file_aocd

from classes.forest import Forest


def count_squares(forest):
    squares = 0

    for tree in forest.trees:
        # calculate the distance from the limits of the grid
        x, y = tree

        dist_from_width = forest.width - x
        dist_from_height = forest.height - y

        # we need the smaller dimension
        if dist_from_width < dist_from_height:
            limit = forest.width
        else:
            # this will handle the opposite AND equals
            limit = forest.height

        for i in range(1, limit):
            poss_corners = (
                (x + i, y),
                (x + i, y + i),
                (x, y + i),
            )
            if all([pc in forest.trees for pc in poss_corners]):
                squares += 1

    return squares


def main():
    example_data, input_data = get_current_file_aocd()

    example_data = example_data.split()
    input_data = input_data.split()

    ex_forest = Forest(example_data)
    in_forest = Forest(input_data)

    part_one_ex = count_squares(ex_forest)
    print(part_one_ex)

    part_one_in = count_squares(in_forest)
    print(part_one_in)

    return


if __name__ == "__main__":
    main()
