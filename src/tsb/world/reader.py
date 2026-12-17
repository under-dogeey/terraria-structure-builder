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
