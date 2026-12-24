from tsb.world.reader import read_tile


def test_read_tile_returns_correct_tile_type_tiles_covered_offset():
    example_one = (b"\x40\xeb", 0)
    example_two = (b"\xff\x40\x03", 1)
    example_three = (b"\xff\xff\x00", 2)

    assert read_tile(*example_one) == (({}, 236, 2))
    assert read_tile(*example_two) == (({}, 4, 3))
    assert read_tile(*example_three) == (({}, 1, 3))


def test_read_tile_returns_correct_liquid_amount_tiles_covered_offset():
    example_one = (b"\x08\x7f", 0)
    example_two = (b"\xff\x48\xff\x62", 1)
    example_three = (b"\x18\x0a", 0)

    assert read_tile(*example_one) == ({"liquid": 1, "amount": 127}, 1, 2)
    assert read_tile(*example_two) == ({"liquid": 1, "amount": 255}, 99, 4)
    assert read_tile(*example_three) == ({"liquid": 3, "amount": 10}, 1, 2)


def test_read_tile_returns_correct_block_type_liquid_amount_tiles_covered_offset():
    example_one = (b"\x42\x35\x37", 0)
    example_two = (b"\xff\x0a\x33\xff", 1)
    example_three = (b"\x02\x00", 0)

    assert read_tile(*example_one) == ({"type": 53}, 56, 3)
    assert read_tile(*example_two) == ({"type": 51, "liquid": 1, "amount": 255}, 1, 4)
    assert read_tile(*example_three) == ({"type": 0}, 1, 2)


def test_read_tile_returns_correct_block_type_with_two_bytes_tiles_covered_offset():
    example_one = (b"\x22\x8d\x01", 0)
    example_two = (b"\xff\x62\x70\x01\x04", 1)

    assert read_tile(*example_one) == ({"type": 397}, 1, 3)
    assert read_tile(*example_two) == ({"type": 368}, 5, 5)
