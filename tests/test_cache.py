from unittest.mock import Mock, call

from dacite.cache import clear_cache, set_cache_size, get_cache_size, cache


def test_cache_size():
    set_cache_size(4321)
    assert get_cache_size() == 4321

    function = Mock()

    cache(function)(get_cache_size())
    set_cache_size(8765)
    cache(function)(get_cache_size())

    set_cache_size(None)
    cache(function)(get_cache_size())

    assert function.call_count == 3
    assert function.mock_calls == [call(4321), call(8765), call(None)]


def test_cache_from_function():
    function = Mock()

    cache(function)()
    cache(function)()

    function.assert_called_once()


def test_clear_cache_and_set_cache_size_affect_decorated_functions():
    calls = []

    @cache
    def function(value):
        calls.append(value)
        return value

    try:
        set_cache_size(2048)
        assert function(1) == 1
        assert function(1) == 1
        assert calls == [1]
        assert function.cache_info().currsize == 1

        clear_cache()
        assert function.cache_info().currsize == 0
        assert function(1) == 1
        assert calls == [1, 1]

        set_cache_size(5)
        assert function.cache_info().maxsize == 5
    finally:
        set_cache_size(2048)
        clear_cache()
