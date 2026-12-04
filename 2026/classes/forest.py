#!/usr/bin/env python3
# forest.py - a simple Python class representing a forest of trees


def get_grid_limits(grid):
    """
    Returns the width and height of the grid

        Inputs:
            grid (list): the puzzle input, split on newlines

        Returns:
            (width, height): the width x height of the grid (a tuple of ints)
    """
    width = len(grid)
    height = len(grid[0])
    return (width, height)


def get_coords_of_trees(grid):
    """
    Gets the (x, y) coordinates of each 'tree' in the grid

        Inputs:
            grid (list): the puzzle input, split on newlines

        Returns:
            trees (list): a list of tuples of all the 'trees' in the grid
    """
    trees = []
    for idx, row in enumerate(grid):
        for jdx, col in enumerate(row):
            if col == "#":
                trees.append((idx, jdx))
    return trees


class Forest:
    def __init__(self, grid):
        self.width, self.height = get_grid_limits(grid)
        self.trees = get_coords_of_trees(grid)
        return
