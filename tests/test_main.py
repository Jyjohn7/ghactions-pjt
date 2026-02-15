import pytest

from src.app.main import add, divide, multiply, subtract


class TestAdd:
    def test_add_positive(self) -> None:
        assert add(2, 3) == 5

    def test_add_negative(self) -> None:
        assert add(-1, -1) == -2

    def test_add_zero(self) -> None:
        assert add(0, 0) == 0


class TestSubtract:
    def test_subtract_positive(self) -> None:
        assert subtract(5, 3) == 2

    def test_subtract_negative(self) -> None:
        assert subtract(-1, -1) == 0


class TestMultiply:
    def test_multiply_positive(self) -> None:
        assert multiply(3, 4) == 12

    def test_multiply_zero(self) -> None:
        assert multiply(5, 0) == 0


class TestDivide:
    def test_divide_normal(self) -> None:
        assert divide(10, 2) == 5.0

    def test_divide_by_zero(self) -> None:
        with pytest.raises(ValueError, match="0으로 나눌 수 없습니다"):
            divide(1, 0)
