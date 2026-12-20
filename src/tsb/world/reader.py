import math
import struct


def read_version(data: bytes) -> int:

    (version,) = struct.unpack("<I", data)

    return version


def read_header(data: bytes):

    (version, _magic, _file_type, _revision, _whole_flags, section_count) = (
        struct.unpack_from("<I7sBIQh", data, 0)
    )

    pointers = struct.unpack_from(f"<{section_count}i", data, 26)

    return (version, pointers)


def read_switches(data: bytes, offset):

    (count,) = struct.unpack_from("<h", data, offset)

    rows = math.ceil(count / 8)
    switches = []

    for item in range(count):
        row = item // 8
        switch = item % 8
        box = data[offset + 2 + row]

        switches.append(bool((box >> switch) & 1))

    return (switches, offset + 2 + rows)


def read_string(data: bytes, offset):

    length = data[offset]

    letter_bytes = data[offset + 1 : offset + 1 + length]

    text = letter_bytes.decode("utf-8")
    end = offset + 1 + length

    return (text, end)
