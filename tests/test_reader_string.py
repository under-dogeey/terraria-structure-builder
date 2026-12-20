from tsb.world.reader import read_string


def test_read_string_returns_correct_text_and_offset():

    example_one = (b"\x03\x63\x61\x74", 0)
    example_two = (b"\xff\x03\x63\x61\x74", 1)
    example_three = (b"\xff\x02\x68\x69", 1)

    assert read_string(*example_one) == ("cat", 4)
    assert read_string(*example_two) == ("cat", 5)
    assert read_string(*example_three) == ("hi", 4)
