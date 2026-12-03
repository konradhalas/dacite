from dataclasses import dataclass
from typing import NamedTuple

from dacite import Config, from_dict


def test_named_tuple_type_hook_with_tuple_cast():
    class Point(NamedTuple):
        x: float

    @dataclass
    class Model:
        point: Point

    result = from_dict(
        Model,
        {"point": {"x": 2.2}},
        Config(type_hooks={Point: lambda data: Point(**data)}, cast=[tuple]),
    )

    assert result.point == Point(x=2.2)
