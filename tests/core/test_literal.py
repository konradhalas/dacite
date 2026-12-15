from dataclasses import dataclass
from typing import Optional

import pytest

from dacite import from_dict
from dacite.exceptions import WrongTypeError
from tests.common import literal_support


@literal_support
def test_from_dict_with_literal():
    from typing import Literal

    @dataclass
    class X:
        l: Literal["A", "B"]

    result = from_dict(X, {"l": "A"})

    assert result == X(l="A")


@literal_support
def test_from_dict_with_literal_and_wrong_value():
    from typing import Literal

    @dataclass
    class X:
        l: Literal["A", "B"]

    with pytest.raises(WrongTypeError) as exception_info:
        from_dict(X, {"l": "C"})


@literal_support
def test_from_dict_with_optional_literal_and_none():
    from typing import Literal

    @dataclass
    class X:
        l: Optional[Literal["A", "B"]]

    result = from_dict(X, {"l": None})

    assert result == X(l=None)


@literal_support
@pytest.mark.parametrize("value", [1, 1.0])
def test_from_dict_rejects_numbers_for_boolean_literal(value):
    from typing import Literal

    @dataclass
    class Settings:
        enabled: Literal[True]

    assert from_dict(Settings, {"enabled": True}) == Settings(enabled=True)

    with pytest.raises(WrongTypeError, match="enabled"):
        from_dict(Settings, {"enabled": value})


@literal_support
def test_from_dict_rejects_boolean_for_integer_literal():
    from typing import Literal

    @dataclass
    class Settings:
        level: Literal[0]

    assert from_dict(Settings, {"level": 0}) == Settings(level=0)

    with pytest.raises(WrongTypeError, match="level"):
        from_dict(Settings, {"level": False})


@literal_support
def test_from_dict_with_optional_literal_and_not_none():
    from typing import Literal

    @dataclass
    class X:
        l: Optional[Literal["A", "B"]]

    result = from_dict(X, {"l": "A"})

    assert result == X(l="A")
