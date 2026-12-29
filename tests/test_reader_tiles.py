import numpy as np

from tsb.world.reader import read_tiles

bits = [False] * 754
bits[28] = True


def test_read_tiles_returns_correct_types_and_position():
    example_one = (b"\x40\x01\x02\x00\x02\x01\x00\x42\x01\x02", 0, bits, 2, 4)
    example_two = (b"\xff\x40\x01\x02\x00\x02\x01\x00\x42\x01\x02", 1, bits, 2, 4)

    grid = np.array([[-1, -1], [-1, 1], [0, 1], [1, 1]])

    example_one_grid = read_tiles(*example_one)[0]
    example_one_position = read_tiles(*example_one)[1]

    example_two_grid = read_tiles(*example_two)[0]
    example_two_position = read_tiles(*example_two)[1]

    assert np.array_equal(grid, example_one_grid)
    assert example_one_position == 10
    assert np.array_equal(grid, example_two_grid)
    assert example_two_position == 11
