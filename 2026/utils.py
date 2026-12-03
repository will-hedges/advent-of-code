#!/usr/bin/env python3
# utils.py - utility functions for Advent of Code problems

import inspect
from pathlib import Path

from aocd.models import Puzzle


def get_current_file_aocd(example=False):
    frame = inspect.currentframe()
    fp = Path(frame.f_back.f_globals["__file__"])

    year = int(fp.parent.name)
    day = int(fp.name.split("_")[1])

    puzzle = Puzzle(year=year, day=day)
    if example:
        data = puzzle.examples[0].input_data
    else:
        data = puzzle.input_data

    return data
