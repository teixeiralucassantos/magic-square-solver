import pytest

from magic_square_solver import construct, is_magic_square


class TestOddOrderConstruction:
    def test_the_classic_3x3_square_has_the_known_magic_constant_15(self):
        grid = construct(3)
        assert is_magic_square(grid)
        assert sum(grid[0]) == 15

    @pytest.mark.parametrize("n", [3, 5, 7, 9])
    def test_every_odd_order_produces_a_valid_magic_square(self, n):
        assert is_magic_square(construct(n))


class TestDoublyEvenConstruction:
    @pytest.mark.parametrize("n", [4, 8, 12])
    def test_every_doubly_even_order_produces_a_valid_magic_square(self, n):
        assert is_magic_square(construct(n))


class TestUnsupportedOrders:
    @pytest.mark.parametrize("n", [2, 6, 10])
    def test_singly_even_and_order_two_raise_value_error(self, n):
        with pytest.raises(ValueError):
            construct(n)


class TestIsMagicSquareValidation:
    def test_a_grid_with_a_repeated_number_is_rejected(self):
        assert is_magic_square([[1, 2, 3], [4, 5, 6], [7, 8, 8]]) is False

    def test_a_grid_with_the_right_numbers_but_wrong_sums_is_rejected(self):
        assert is_magic_square([[1, 2, 3], [4, 5, 6], [7, 9, 8]]) is False
