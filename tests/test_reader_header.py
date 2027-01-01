import pytest

from tsb.world.reader import read_header


def test_reader_header_returns_correct_pointers():

    fake_header = (
        b"\x49\x01\x00\x00"
        + b"relogic"
        + b"\x02"
        + b"\x01\x00\x00\x00"
        + b"\x00\x00\x00\x00\x00\x00\x00\x00"
        + b"\x02\x00"
        + b"\x64\x00\x00\x00"
        + b"\xc8\x00\x00\x00"
    )

    fake_header_two = (
        b"\x49\x01\x00\x00"
        + b"relogic"
        + b"\x02"
        + b"\x01\x00\x00\x00"
        + b"\x00\x00\x00\x00\x00\x00\x00\x00"
        + b"\x03\x00"
        + b"\x07\x00\x00\x00"
        + b"\x2c\x01\x00\x00"
        + b"\xe8\x03\x00\x00"
    )

    assert read_header(fake_header) == (329, (100, 200))
    assert read_header(fake_header_two) == (329, (7, 300, 1000))


def test_reader_header_rejects_wrong_magic():
    fake_header = (
        b"\x49\x01\x00\x00"
        + b"relugic"
        + b"\x02"
        + b"\x01\x00\x00\x00"
        + b"\x00\x00\x00\x00\x00\x00\x00\x00"
        + b"\x02\x00"
        + b"\x64\x00\x00\x00"
        + b"\xc8\x00\x00\x00"
    )

    with pytest.raises(ValueError):
        read_header(fake_header)


def test_reader_header_rejects_wrong_file_type():
    fake_header = (
        b"\x49\x01\x00\x00"
        + b"relogic"
        + b"\x01"
        + b"\x01\x00\x00\x00"
        + b"\x00\x00\x00\x00\x00\x00\x00\x00"
        + b"\x02\x00"
        + b"\x64\x00\x00\x00"
        + b"\xc8\x00\x00\x00"
    )

    with pytest.raises(ValueError):
        read_header(fake_header)
