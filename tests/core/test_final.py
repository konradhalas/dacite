from dataclasses import dataclass
from typing import Final, List, Optional

import pytest

from dacite import from_dict
from dacite.exceptions import WrongTypeError


def test_from_dict_with_final():
    @dataclass
    class X:
        a: Final[int]

    assert from_dict(X, {"a": 2}) == X(a=2)

    with pytest.raises(WrongTypeError):
        from_dict(X, {"a": "2"})


def test_from_dict_with_final_collection():
    @dataclass
    class X:
        a: Final[List[int]]

    assert from_dict(X, {"a": [1, 2]}) == X(a=[1, 2])

    with pytest.raises(WrongTypeError):
        from_dict(X, {"a": ["1"]})


def test_from_dict_with_final_dataclass():
    @dataclass
    class Inner:
        i: int

    @dataclass
    class X:
        inner: Final[Inner]

    assert from_dict(X, {"inner": {"i": 2}}) == X(inner=Inner(i=2))


def test_from_dict_with_bare_final():
    @dataclass
    class X:
        a: Final = 1

    assert from_dict(X, {"a": 2}) == X(a=2)


def test_from_dict_with_final_optional():
    @dataclass
    class X:
        a: Final[Optional[int]] = None

    assert from_dict(X, {}) == X(a=None)
    assert from_dict(X, {"a": None}) == X(a=None)
    assert from_dict(X, {"a": 2}) == X(a=2)
