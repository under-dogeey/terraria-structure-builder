from tsb.world.reader import read_bits


def test_reader_bits_returns_correct_bits_and_offset():

    example_one = (b"\x0a\x00\x05\x02", 0)
    example_two = (b"\x04\x00\x09", 0)
    example_three = (b"\xff\x04\x00\x09", 1)

    assert read_bits(*example_one) == (
        [True, False, True, False, False, False, False, False, False, True],
        4,
    )
    assert read_bits(*example_two) == ([True, False, False, True], 3)
    assert read_bits(*example_three) == ([True, False, False, True], 4)
