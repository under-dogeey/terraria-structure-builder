from tsb.world.reader import read_world_info


def test_read_world_info_returns_correct_info_and_offset():
    example_one = (
        bytes(24)
        + b"\x2c\x01\x00\x00"
        + bytes(16)
        + b"\xb0\x04\x00\x00"
        + b"\x78\x05\x00\x00"
        + bytes(98)
        + b"\x19\x00\x00\x00"
        + b"\x3c\x00\x00\x00"
        + b"\x00\x00\x00\x00\x00\x00\xe0\x3f"
        + b"\x00\x00\x00\x00\x00\x00\xf0\x3f",
        0,
    )

    example_two = (
        (b"\xff" * 56)
        + bytes(24)
        + b"\xb0\x04\x00\x00"
        + bytes(16)
        + b"\x20\x03\x00\x00"
        + b"\x84\x03\x00\x00"
        + bytes(98)
        + b"\x32\x00\x00\x00"
        + b"\x28\x00\x00\x00"
        + b"\x00\x00\x00\x00\x00\x00\x00\x40"
        + b"\x00\x00\x00\x00\x00\x00\x10\x40",
        56,
    )

    assert read_world_info(*example_one) == ((300, 1200, 1400, 25, 60, 0.5, 1.0), 174)
    assert read_world_info(*example_two) == ((1200, 800, 900, 50, 40, 2.0, 4.0), 230)
