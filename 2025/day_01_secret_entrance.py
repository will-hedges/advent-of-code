#!/usr/bin/env python3
# day_01_secret_entrance.py - TODO


from aocd import data

from dial import Dial


def main():
    """
    with open("test_data/day_01.txt", "r") as data:
        data = data.read()
    """
    turns = [(x[0], int(x[1:])) for x in data.split("\n")]
    dial = Dial()

    part_one = 0
    for direction, clicks in turns:
        dial.turn(direction, clicks)
        if dial.pos == 0:
            part_one += 1
    print(part_one)

    return


if __name__ == "__main__":
    main()
