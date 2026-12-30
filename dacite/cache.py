from functools import lru_cache, wraps
from typing import Any, Callable, List, Optional, TypeVar

T = TypeVar("T", bound=Callable)

__MAX_SIZE: Optional[int] = 2048
__CACHED_FUNCTIONS: List[Callable] = []


@lru_cache(maxsize=None)
def cache(function: T) -> T:
    """Cache ``function`` with the size set by :func:`set_cache_size`.

    The returned wrapper delegates to an ``lru_cache`` instance that is
    rebuilt whenever the cache size changes, so ``set_cache_size`` and
    ``clear_cache`` also affect functions that were decorated earlier.
    """

    def make_cached_function() -> Callable:
        return lru_cache(maxsize=get_cache_size(), typed=True)(function)

    state = {"cached": make_cached_function()}

    @wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        return state["cached"](*args, **kwargs)

    def cache_info() -> Any:
        return state["cached"].cache_info()  # type: ignore[attr-defined]

    def cache_clear() -> None:
        state["cached"].cache_clear()  # type: ignore[attr-defined]

    def reset_cache() -> None:
        state["cached"] = make_cached_function()

    wrapper.cache_info = cache_info  # type: ignore[attr-defined]
    wrapper.cache_clear = cache_clear  # type: ignore[attr-defined]
    wrapper._reset_cache = reset_cache  # type: ignore[attr-defined]
    __CACHED_FUNCTIONS.append(wrapper)
    return wrapper  # type: ignore[return-value]


def set_cache_size(size: Optional[int]) -> None:
    global __MAX_SIZE  # pylint: disable=global-statement
    __MAX_SIZE = size
    for cached_function in __CACHED_FUNCTIONS:
        cached_function._reset_cache()  # type: ignore[attr-defined]


def get_cache_size() -> Optional[int]:
    return __MAX_SIZE


def clear_cache() -> None:
    for cached_function in __CACHED_FUNCTIONS:
        cached_function.cache_clear()  # type: ignore[attr-defined]
