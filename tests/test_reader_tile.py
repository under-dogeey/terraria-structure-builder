from tsb.world.reader import read_tile

switches = [False] * 754
switches[28] = True


def test_read_tile_returns_correct_tile_type_tiles_covered_offset():
    example_one = (b"\x40\xeb", 0)
    example_two = (b"\xff\x40\x03", 1)
    example_three = (b"\xff\xff\x00", 2)

    assert read_tile(*example_one, switches) == (({}, 236, 2))
    assert read_tile(*example_two, switches) == (({}, 4, 3))
    assert read_tile(*example_three, switches) == (({}, 1, 3))


def test_read_tile_returns_correct_liquid_amount_tiles_covered_offset():
    example_one = (b"\x08\x7f", 0)
    example_two = (b"\xff\x48\xff\x62", 1)
    example_three = (b"\x18\x0a", 0)

    assert read_tile(*example_one, switches) == ({"liquid": 1, "amount": 127}, 1, 2)
    assert read_tile(*example_two, switches) == ({"liquid": 1, "amount": 255}, 99, 4)
    assert read_tile(*example_three, switches) == ({"liquid": 3, "amount": 10}, 1, 2)


def test_read_tile_returns_correct_block_type_liquid_amount_tiles_covered_offset():
    example_one = (b"\x42\x35\x37", 0)
    example_two = (b"\xff\x0a\x33\xff", 1)
    example_three = (b"\x02\x00", 0)

    assert read_tile(*example_one, switches) == ({"type": 53}, 56, 3)
    assert read_tile(*example_two, switches) == (
        {"type": 51, "liquid": 1, "amount": 255},
        1,
        4,
    )
    assert read_tile(*example_three, switches) == ({"type": 0}, 1, 2)


def test_read_tile_returns_correct_block_type_with_two_bytes_tiles_covered_offset():
    example_one = (b"\x22\x8d\x01", 0)
    example_two = (b"\xff\x62\x70\x01\x04", 1)

    assert read_tile(*example_one, switches) == ({"type": 397}, 1, 3)
    assert read_tile(*example_two, switches) == ({"type": 368}, 5, 5)


def test_read_tile_returns_correct_block_type_uv_liquid_amount_tiles_covered_offset():
    example_one = (b"\x02\x1c\x00\x00\x6c\x00", 0)
    example_two = (b"\xff\x0a\x1c\x24\x00\x0e\x01\xff", 1)

    assert read_tile(*example_one, switches) == ({"type": 28, "u": 0, "v": 108}, 1, 6)
    assert read_tile(*example_two, switches) == (
        {"type": 28, "u": 36, "v": 270, "liquid": 1, "amount": 255},
        1,
        8,
    )


def test_read_tile_returns_correct_block_type_wall_offset():
    example_one = (b"\x46\x01\xd3\x15", 0)
    example_two = (b"\x07\x14\xd3\xff", 1)

    assert read_tile(*example_one, switches) == ({"type": 1, "wall": 211}, 22, 4)
    assert read_tile(*example_two, switches) == (
        {"wall": 211, "liquid": 2, "amount": 255},
        1,
        4,
    )


def test_read_tile_returns_correct_count_and_offset():
    example_one = (b"\x82\x01\x0a\x02", 0)
    example_two = (b"\x07\x80\x0f\x01", 1)

    assert read_tile(*example_one, switches) == ({"type": 1}, 523, 4)
    assert read_tile(*example_two, switches) == ({}, 272, 4)


def test_read_tile_chains_correct_flag_bytes():
    example_one = (b"\x03\x30\x35", 0)
    example_two = (b"\x43\x03\x02\x01\x02", 0)
    example_three = (b"\x07\x03\x01\x01\x02\x35", 1)

    assert read_tile(*example_one, switches) == ({"type": 53}, 1, 3)
    assert read_tile(*example_two, switches) == ({"type": 1}, 3, 5)
    assert read_tile(*example_three, switches) == ({"type": 53}, 1, 6)


def test_read_tile_returns_correct_info_count_and_offset_during_shimmer():
    example_one = (b"\x09\x01\x80\x7f", 0)
    example_two = (b"\x49\x01\x80\xff\x02", 0)

    assert read_tile(*example_one, switches) == ({"liquid": 4, "amount": 127}, 1, 4)
    assert read_tile(*example_two, switches) == ({"liquid": 4, "amount": 255}, 3, 5)


def test_read_tile_returns_correct_wall_paint_count_and_offset():
    example_one = (b"\x45\x01\x10\x5c\x1a\x03", 0)
    example_two = (b"\x03\x01\x08\x1c\x00\x00\x6c\x00\x0d", 0)
    example_three = (b"\x4d\x01\x40\x2c\xff\x01\x05", 0)
    example_four = (b"\x03\x01\x08\x01\x0d", 0)

    assert read_tile(*example_one, switches) == ({"wall": 92, "wall_paint": 26}, 4, 6)
    assert read_tile(*example_two, switches) == (
        {"type": 28, "u": 0, "v": 108, "paint": 13},
        1,
        9,
    )
    assert read_tile(*example_three, switches) == (
        {"wall": 300, "liquid": 1, "amount": 255},
        6,
        7,
    )
    assert read_tile(*example_four, switches) == ({"type": 1, "paint": 13}, 1, 5)
