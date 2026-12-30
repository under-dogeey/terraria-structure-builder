from tsb.world.reader import read_footer


def test_read_footer_returns_correct_flag_name_world_id_and_end():
    example_one = (b"\x01\x03\x63\x61\x74\x2c\x01\x00\x00", 0)
    example_two = (b"\xff\xff\x01\x02\x68\x69\xb0\x04\x00\x00", 2)

    assert read_footer(*example_one) == ((1, "cat", 300), 9)
    assert read_footer(*example_two) == ((1, "hi", 1200), 10)
