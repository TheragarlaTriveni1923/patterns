#!/usr/bin/env python3
"""
Diamond pattern with vertical '|' and horizontal '-' axes and characters placed
around the diamond perimeter from a repeating phrase.

Example (n = 21, phrase = "FORMULATIONQUESTION"):
    Enter number of lines for the pattern (odd number >= 3): 21
    Enter the phrase to use (leave empty for default): FORMULATIONQUESTION

This will produce a diamond similar to the image you provided. The phrase is
repeated as necessary to fill all perimeter letter positions.
"""
from itertools import cycle

def build_diamond(n: int, phrase: str):
    if n < 3 or n % 2 == 0:
        raise ValueError("n must be an odd integer >= 3")

    # Create n x n grid filled with spaces
    grid = [[" " for _ in range(n)] for _ in range(n)]
    center = n // 2
    chars = cycle(phrase)  # repeat phrase as needed

    for i in range(n):
        k = abs(i - center)
        left_col = k
        right_col = n - 1 - k

        # Place letters on the slanted perimeter:
        if left_col == right_col:
            # top and bottom rows: only one position (center column)
            grid[i][left_col] = next(chars)
        else:
            # place left and right letters (order: left, then right)
            grid[i][left_col] = next(chars)
            grid[i][right_col] = next(chars)

        # Draw vertical axis '|' at center column for all rows except top/bottom
        if i not in (0, n - 1):
            grid[i][center] = "|"

        # Draw horizontal axis '-' on the center row, but don't overwrite
        # the letters at the extreme left/right or the vertical '|' at center.
        if i == center:
            for c in range(n):
                if c not in (left_col, right_col, center):
                    grid[i][c] = "-"

    return grid

def print_diamond(grid):
    # Print with a single space between columns for better readability
    for row in grid:
        print("".join(ch + " " for ch in row).rstrip())

def main():
    try:
        n_str = input("Enter number of lines for the pattern : ").strip()
        n = int(n_str)
    except ValueError:
        print("Invalid number. Please enter an odd integer >= 3.")
        return

    phrase = input("Enter the phrase to place around the diamond (default 'FORMULATIONQUESTION'): ").strip()
    if not phrase:
        phrase = "FORMULATIONQUESTION"

    grid = build_diamond(n, phrase)
    print()
    print_diamond(grid)

if __name__ == "__main__":
    main()