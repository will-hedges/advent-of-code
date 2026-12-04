#!/usr/bin/env python3
# utils.py - utility functions for Advent of Code problems

import inspect
from pathlib import Path

from aocd.models import Puzzle


def get_current_file_aocd():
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
    input_fp = base_fp.with_name(base_fp.name + "_input.txt")

    # this block looks for previously cached puzzle inputs, otherwise will
    # download them
    try:
        with open(example_fp, "r") as example_file:
            example_data = example_file.read()
        with open(input_fp, "r") as input_file:
            input_data = input_file.read()

    except FileNotFoundError:
        puzzle = Puzzle(year=year, day=day)
        example_data = puzzle.examples[0].input_data
        input_data = puzzle.input_data

        with open(example_fp, "w") as examplefile:
            examplefile.write(example_data)
        with open(input_fp, "w") as datafile:
            datafile.write(input_data)

    return (example_data, input_data)
