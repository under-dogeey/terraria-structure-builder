from tsb.world.reader import read_tile


def test_read_tile_returns_correct_tile_type_tiles_covered_offset():
    example_one = (b"\x40\xeb", 0)
    example_two = (b"\xff\x40\x03", 1)
    example_three = (b"\xff\xff\x00", 2)

    assert read_tile(*example_one) == (({}, 236, 2))
    assert read_tile(*example_two) == (({}, 4, 3))
    assert read_tile(*example_three) == (({}, 1, 3))
