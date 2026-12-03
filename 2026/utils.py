#!/usr/bin/env python3
# utils.py - utility functions for Advent of Code problems

import inspect
from pathlib import Path

from aocd.models import Puzzle


def get_current_file_aocd(example=False):
    frame = inspect.currentframe()
    fp = Path(frame.f_back.f_globals["__file__"])

    # i always name files the same, so let's parse the year and day here
    year = int(fp.parent.name)
    day = int(fp.name.split("_")[1])

    # look for my inputs directory within this year
    inputs_dir = fp.parent / "inputs"
    inputs_dir.mkdir(parents=True, exist_ok=True)

    # go ahead and get all the different file paths we need
    base_fp = inputs_dir / f"day_{str(day).zfill(2)}_{year}"
    example_fp = base_fp.with_name(base_fp.name + "_example.txt")
    input_fp = base_fp.with_suffix(".txt")

    # this block looks for previously cached puzzle inputs, otherwise will
    # download them
    if example:
        try:
            with open(example_fp, "r") as infile:
                data = infile.read()
        except FileNotFoundError:
            puzzle = Puzzle(year=year, day=day)
            data = puzzle.examples[0].input_data
            with open(example_fp, "w") as outfile:
                outfile.write(data)

    else:
        try:
            with open(input_fp, "r") as infile:
                data = infile.read()
        except FileNotFoundError:
            puzzle = Puzzle(year=year, day=day)
            data = puzzle.input_data
            with open(input_fp, "w") as outfile:
                outfile.write(data)

    return data
