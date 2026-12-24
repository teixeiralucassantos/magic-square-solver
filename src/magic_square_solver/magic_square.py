"""A magic square constructor and verifier - built from scratch -
builds an NxN grid containing every number from 1 to N² exactly
once, where every row, every column, and both main diagonals sum
to the same "magic constant", using the classic odd-order Siamese
method and the doubly-even complement method - each a different
closed-form construction, not a search.

## The Siamese method (odd orders)

Starting just above the middle of the top row, each successive
number is placed one step up and one step right of the previous
one, wrapping around the grid's edges as if it were a torus. When
that next cell is already filled, the rule instead drops straight
down one row from the previous number. This single simple rule,
repeated N² times, provably produces a valid magic square for every
odd N - no search or backtracking needed.

## The doubly-even complement method (orders divisible by 4)

The grid is first filled in plain reading order, 1 to N², row by
row. Then, within each 4x4 block of the grid, the cells lying on
either diagonal of that block have their value replaced by its
"complement" (N² + 1 minus the original value); every other cell is
left untouched. This fixed replacement pattern is mathematically
guaranteed to balance every row, column, and diagonal sum back to
the magic constant.

## Why singly-even orders (2, 6, 10, ...) aren't constructed here

Singly-even magic squares need a substantially more involved
method (commonly the "LUX" method, which splits the grid into four
quadrants and does region-by-region swaps) that doesn't reduce to
either method above - `construct` raises `ValueError` for those
orders (and for order 2, which has no magic square at all) rather
than silently producing something incorrect.
"""

from __future__ import annotations

__all__ = ["construct", "is_magic_square"]


def _construct_odd(n):
    grid = [[0] * n for _ in range(n)]
    row, col = 0, n // 2

    for number in range(1, n * n + 1):
        grid[row][col] = number
        next_row, next_col = (row - 1) % n, (col + 1) % n
        if grid[next_row][next_col] != 0:
            next_row, next_col = (row + 1) % n, col
        row, col = next_row, next_col

    return grid


def _construct_doubly_even(n):
    grid = [[r * n + c + 1 for c in range(n)] for r in range(n)]
    total = n * n

    for r in range(n):
        for c in range(n):
            block_r, block_c = r % 4, c % 4
            if block_r == block_c or block_r + block_c == 3:
                grid[r][c] = total + 1 - grid[r][c]

    return grid


def construct(n):
    """Returns an `n`x`n` magic square. Raises `ValueError` for
    `n < 3` or for singly-even orders (`n % 4 == 2`), which this
    module does not construct."""
    if n < 3:
        raise ValueError(f"no magic square exists for order {n}")
    if n % 2 == 1:
        return _construct_odd(n)
    if n % 4 == 0:
        return _construct_doubly_even(n)
    raise ValueError(f"singly-even order {n} is not supported by this constructor")


def is_magic_square(grid):
    """Returns whether `grid` is a valid magic square: every number
    from 1 to N² appears exactly once, and every row, column, and
    both main diagonals share the same sum."""
    n = len(grid)
    if any(len(row) != n for row in grid):
        return False

    values = [value for row in grid for value in row]
    if sorted(values) != list(range(1, n * n + 1)):
        return False

    magic_constant = n * (n * n + 1) // 2

    for row in grid:
        if sum(row) != magic_constant:
            return False
    for c in range(n):
        if sum(grid[r][c] for r in range(n)) != magic_constant:
            return False

    if sum(grid[i][i] for i in range(n)) != magic_constant:
        return False
    if sum(grid[i][n - 1 - i] for i in range(n)) != magic_constant:
        return False

    return True
