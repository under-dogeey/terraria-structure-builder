import struct


def read_version(data: bytes) -> int:

    (version,) = struct.unpack("<I", data)

    return version
