import struct

import numpy as np

from tsb.world.reader import read_world

header = (
    b"\x49\x01\x00\x00"
    + b"relogic"
    + b"\x02"
    + b"\x01\x00\x00\x00"
    + b"\x00\x00\x00\x00\x00\x00\x00\x00"
    + b"\x0b\x00"
) + struct.pack("<11i", 74, 260, 270, 270, 270, 270, 270, 270, 270, 270, 275)

bits = b"\x0a\x00\x04\02"
name = b"\x03\x63\x61\x74"
seed = b"\x02\x68\x69"
world_info = (
    bytes(24)
    + b"\x2c\x01\x00\x00"
    + bytes(16)
    + b"\x04\x00\x00\x00"
    + b"\x02\x00\x00\x00"
    + bytes(98)
    + b"\x19\x00\x00\x00"
    + b"\x3c\x00\x00\x00"
    + b"\x00\x00\x00\x00\x00\x00\xe0\x3f"
    + b"\x00\x00\x00\x00\x00\x00\xf0\x3f"
)
junk = b"\xff\xff\xff\xff\xff"
tiles = b"\x40\x01\x02\x00\x02\x01\x00\x42\x01\x02"
junk_two = b"\xff\xff\xff\xff\xff"


footer = b"\x01\x03\x63\x61\x74\x2c\x01\x00\x00"

fake_world = header + bits + name + seed + world_info + junk + tiles + junk_two + footer


def test_world_returns_correct_length():

    assert len(header) == 70
    assert len(bits) == 4
    assert len(name) == 4
    assert len(seed) == 3
    assert len(junk) == 5
    assert len(junk_two) == 5
    assert len(world_info) == 174
    assert len(tiles) == 10
    assert len(footer) == 9
    assert len(fake_world) == 284


def test_read_world_returns_correct_fields():

    world = read_world(fake_world)
    grid = np.array([[-1, -1], [-1, 1], [0, 1], [1, 1]])

    assert world.version == 329
    assert world.name == "cat"
    assert world.seed == "hi"
    assert world.world_id == 300
    assert world.height == 4
    assert world.width == 2
    assert world.spawn_x == 25
    assert world.spawn_y == 60
    assert world.ground == 0.5
    assert world.rock == 1.0
    assert np.array_equal(grid, world.grids["type"])
