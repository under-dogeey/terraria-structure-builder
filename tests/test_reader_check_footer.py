import pytest

from tsb.world.reader import check_footer


def test_check_footer_accepts_flag_name_and_world_id():
    check_footer("cat", 300, (1, "cat", 300))


def test_check_footer_rejects_flag():
    with pytest.raises(ValueError):
        check_footer("cat", 300, (0, "cat", 300))


def test_check_footer_rejects_name():
    with pytest.raises(ValueError):
        check_footer("cat", 300, (1, "cot", 300))


def test_check_footer_rejects_world_id():
    with pytest.raises(ValueError):
        check_footer("cat", 300, (1, "cat", 301))
