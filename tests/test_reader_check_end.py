import pytest

from tsb.world.reader import check_end


def test_check_end_accepts_end_and_expected():
    check_end("bits", 167, 167)


def test_check_end_rejects_end_and_expected():
    with pytest.raises(ValueError):
        check_end("bits", 166, 167)
