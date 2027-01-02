import math
import struct

import numpy as np

from tsb.world.model import World


def read_version(data: bytes) -> int:

    (version,) = struct.unpack("<I", data)

    return version


def read_header(data: bytes):

    (version, magic, file_type, _revision, _whole_flags, section_count) = (
        struct.unpack_from("<I7sBIQh", data, 0)
    )

    if magic != b"relogic":
        raise ValueError(f"magic name {magic} is not relogic")

    if file_type != 2:
        raise ValueError(f"file type {file_type} is not type 2")

    pointers = struct.unpack_from(f"<{section_count}i", data, 26)

    return (version, pointers)


def read_bits(data: bytes, offset):

    (count,) = struct.unpack_from("<h", data, offset)

    rows = math.ceil(count / 8)
    bits = []

    for item in range(count):
        row = item // 8
        bit = item % 8
        byte = data[offset + 2 + row]

        bits.append(bool((byte >> bit) & 1))

    return (bits, offset + 2 + rows)


def read_string(data: bytes, offset):

    length = data[offset]

    letter_bytes = data[offset + 1 : offset + 1 + length]

    text = letter_bytes.decode("utf-8")
    end = offset + 1 + length

    return (text, end)


def read_world_info(data: bytes, offset):

    format_string = "<24xi16xii98xiidd"

    (world_id, height, width, spawn_x, spawn_y, ground, rock) = struct.unpack_from(
        f"{format_string}", data, offset
    )

    end = offset + struct.calcsize(f"{format_string}")

    return ((world_id, height, width, spawn_x, spawn_y, ground, rock), end)


def read_tile(data: bytes, offset, bits):

    tile_info = {}

    position = offset

    flags_byte = data[position]
    flags_byte_two = flags_byte_three = 0

    position += 1
    tiles_covered = 1

    if (flags_byte >> 0) & 1:
        flags_byte_two = data[position]
        position += 1

    if (flags_byte_two >> 0) & 1:
        flags_byte_three = data[position]
        position += 1

    if (flags_byte_three >> 0) & 1:
        position += 1

    if (flags_byte >> 1) & 1:
        if (flags_byte >> 5) & 1:
            (type_byte,) = struct.unpack_from("<H", data, position)

            tile_info["type"] = type_byte

            position += 2

        else:
            type_byte = data[position]

            tile_info["type"] = type_byte

            position += 1

        if bits[type_byte]:
            (u_byte, v_byte) = struct.unpack_from("<hh", data, position)

            tile_info["u"] = u_byte
            tile_info["v"] = v_byte

            position += 4

        if (flags_byte_three >> 3) & 1:
            paint_byte = data[position]
            tile_info["paint"] = paint_byte

            position += 1

    if (flags_byte >> 2) & 1:
        wall_byte = data[position]
        tile_info["wall"] = wall_byte

        position += 1

        if (flags_byte_three >> 4) & 1:
            wall_paint_byte = data[position]
            tile_info["wall_paint"] = wall_paint_byte

            position += 1

    liquid = (flags_byte >> 3) & 3

    if liquid:
        amount_byte = data[position]

        if (flags_byte_three >> 7) & 1:
            liquid = 4

        tile_info["liquid"] = liquid
        tile_info["amount"] = amount_byte

        position += 1

    if (flags_byte_three >> 6) & 1:
        wall_byte_two = data[position] * 256
        tile_info["wall"] += wall_byte_two

        position += 1

    if (flags_byte >> 6) & 1:
        count_byte = data[position]

        tiles_covered += count_byte

        position += 1

    elif (flags_byte >> 7) & 1:
        (count_byte,) = struct.unpack_from("<H", data, position)

        tiles_covered += count_byte

        position += 2

    return (tile_info, tiles_covered, position)


def read_tiles(data: bytes, offset, bits, width, height):

    type_grid = np.full((height, width), -1)
    wall_grid = np.full((height, width), 0)
    liquid_grid = np.full((height, width), 0)
    amount_grid = np.full((height, width), 0)

    position = offset

    for x in range(width):
        y = 0
        while y < height:
            record = read_tile(data, position, bits)

            tile_info = record[0]
            tiles_covered = record[1]
            new_position = record[2]

            if "type" in tile_info:
                type_grid[y : y + tiles_covered, x] = tile_info["type"]

            if "wall" in tile_info:
                wall_grid[y : y + tiles_covered, x] = tile_info["wall"]

            if "liquid" in tile_info and "amount" in tile_info:
                liquid_grid[y : y + tiles_covered, x] = tile_info["liquid"]
                amount_grid[y : y + tiles_covered, x] = tile_info["amount"]

            y += tiles_covered
            position = new_position

    grids = {
        "type": type_grid,
        "wall": wall_grid,
        "liquid": liquid_grid,
        "amount": amount_grid,
    }

    return (grids, position)


def read_footer(data: bytes, offset):

    position = offset
    flags = data[position]

    position += 1

    name, position = read_string(data, position)
    (world_id,) = struct.unpack_from("<i", data, position)

    position += 4

    return ((flags, name, world_id), position)


def check_footer(name, world_id, footer):

    if not footer[0]:
        raise ValueError("invalid flags byte")

    if name != footer[1]:
        raise ValueError(f"header name {name} and footer name {footer[1]} don't match")

    if world_id != footer[2]:
        raise ValueError(
            f"header world_id {world_id} and footer world_id {footer[2]} don't match"
        )


def check_end(part, end, expected):

    if end != expected:
        raise ValueError(f"{part} ended at {end}, expected {expected}")


def read_world(data):

    version, pointers = read_header(data)

    bits, end_offset = read_bits(data, 70)
    check_end("bits", end_offset, pointers[0])

    name, end_offset_two = read_string(data, end_offset)

    seed, end_offset_three = read_string(data, end_offset_two)

    (world_id, height, width, spawn_x, spawn_y, ground, rock), _ = read_world_info(
        data, end_offset_three
    )
    grids, end_offset_four = read_tiles(data, pointers[1], bits, width, height)
    check_end("tiles", end_offset_four, pointers[2])

    footer, end_offset_six = read_footer(data, pointers[10])
    check_end("footer", end_offset_six, len(data))

    check_footer(name, world_id, footer)

    return World(
        version,
        name,
        seed,
        world_id,
        height,
        width,
        spawn_x,
        spawn_y,
        ground,
        rock,
        grids,
    )
