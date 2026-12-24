# magic-square-solver

A magic square constructor and verifier - built entirely from
scratch - builds an NxN grid containing every number from 1 to N²
exactly once, where every row, column, and both main diagonals sum
to the same magic constant, using the classic Siamese method (odd
orders) and the doubly-even complement method (orders divisible by
4) - closed-form constructions, not a search.

## Decisions worth knowing

- **The Siamese method (odd orders)**: starting just above the
  middle of the top row, each number is placed one step up and one
  right of the previous one, wrapping around the grid's edges; when
  that cell is already filled, the rule drops straight down one row
  instead. A single simple rule, repeated N² times, provably
  produces a valid magic square for every odd N.
- **The doubly-even complement method (orders divisible by 4)**:
  the grid is filled 1 to N² in plain reading order, then every
  cell on either diagonal of each 4x4 block has its value replaced
  by its complement (N² + 1 minus the value) - a fixed pattern
  mathematically guaranteed to balance every sum.
- **Singly-even orders (2, 6, 10, ...) are explicitly unsupported**:
  they need a substantially more involved method (the "LUX"
  method) that doesn't reduce to either method above - `construct`
  raises `ValueError` rather than silently producing something
  incorrect.

## Usage

```python
from magic_square_solver import construct, is_magic_square

grid = construct(4)      # Dürer's 4x4 square, magic constant 34
is_magic_square(grid)    # True
```

## Tests

`pytest` (13 parametrized tests across odd orders 3/5/7/9,
doubly-even orders 4/8/12, and the three unsupported singly-even/
order-2 cases) plus an end-to-end demo: the classic Lo Shu 3x3
square (magic constant 15), Dürer's 4x4 square (magic constant 34),
larger 9x9 and 8x8 squares, and confirmation that unsupported
orders correctly raise.

- `test_the_classic_3x3_square_has_the_known_magic_constant_15` and
  the 4x4 demo check are the strongest available correctness checks -
  cross-checked against well-documented historical magic squares,
  not just internal self-consistency.

## Known limitations

- Does not construct singly-even order magic squares (order ≡ 2 mod
  4, such as 6, 10, 14) - these need the LUX method, a
  quadrant-splitting construction not implemented here.
- `construct` always returns one specific valid magic square per
  order (determined by its method), not an arbitrary or random one
  among the many that exist for most orders.
