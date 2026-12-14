import pytest

from calc_demo.calc import add, divide, subtract


def test_add_整数():
    assert add(1, 2) == 3


def test_add_负数():
    assert add(-1, -2) == -3


def test_add_浮点数():
    # 0.1 + 0.2 在二进制浮点下是 0.30000000000000004，用 approx 比较
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_divide_正常除法():
    assert divide(6, 3) == 2


def test_divide_除零抛出异常():
    with pytest.raises(ValueError, match="除数不能为零"):
        divide(1, 0)

def test_subtract_整数():
    assert subtract(2, 1) == 1

def test_subtract_结果负数():
    assert subtract(1, 2) == -1

def test_subtract_负数相减():
    assert subtract(-1, -2) == -4