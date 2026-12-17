from tsb.world.reader import read_version


def test_read_version_decodes_little_endian():

    assert read_version(b"\x2c\x01\x00\x00") == 300
    assert read_version(b"\x0a\x00\x00\x00") == 10
    assert read_version(b"\xff\xff\xff\xff") == 4294967295
