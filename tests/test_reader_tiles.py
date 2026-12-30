import numpy as np

from tsb.world.reader import read_tiles

bits = [False] * 754
bits[28] = True


def test_read_tiles_returns_correct_types_and_position():
    example_one = (b"\x40\x01\x02\x00\x02\x01\x00\x42\x01\x02", 0, bits, 2, 4)
    example_two = (b"\xff\x40\x01\x02\x00\x02\x01\x00\x42\x01\x02", 1, bits, 2, 4)

    grid = np.array([[-1, -1], [-1, 1], [0, 1], [1, 1]])

    example_one_grid_type = read_tiles(*example_one)[0]["type"]
    example_one_position = read_tiles(*example_one)[1]

    example_two_grid = read_tiles(*example_two)[0]["type"]
    example_two_position = read_tiles(*example_two)[1]

    assert np.array_equal(grid, example_one_grid_type)
    assert example_one_position == 10
    assert np.array_equal(grid, example_two_grid)
    assert example_two_position == 11


def test_read_tiles_returns_correct_walls_and_position():

    grids = {}

    grids["type"] = np.array([[1, -1], [1, -1]])
    grids["wall"] = np.array([[3, 5], [3, 0]])

    example_one = (b"\x46\x01\x03\x01\x04\x05\x00", 0, bits, 2, 2)

    example_one_grid_type = read_tiles(*example_one)[0]["type"]
    example_one_grid_wall = read_tiles(*example_one)[0]["wall"]
    example_one_position = read_tiles(*example_one)[1]

    assert np.array_equal(grids["type"], example_one_grid_type)
    assert np.array_equal(grids["wall"], example_one_grid_wall)
    assert example_one_position == 7


def test_read_tiles_returns_correct_liquid_and_amount_grids():

    grids = {}

    grids["liquid"] = np.array([[1, 2], [1, 0], [0, 0]])
    grids["amount"] = np.array([[255, 100], [255, 0], [0, 0]])

    example_one = (b"\x48\xff\x01\x02\x01\x10\x64\x40\x01", 0, bits, 2, 3)

    example_one_grid_liquid = read_tiles(*example_one)[0]["liquid"]
    example_one_grid_amount = read_tiles(*example_one)[0]["amount"]
    example_one_position = read_tiles(*example_one)[1]

    assert np.array_equal(grids["liquid"], example_one_grid_liquid)
    assert np.array_equal(grids["amount"], example_one_grid_amount)

    assert example_one_position == 9
