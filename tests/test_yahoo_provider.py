import pytest

from providers.yahoo_provider import get_yahoo_symbol, to_volume


def test_get_yahoo_symbol_maps_the_benchmark():
    assert get_yahoo_symbol("SP500") == "^GSPC"


def test_get_yahoo_symbol_unknown_ticker_raises_key_error():
    with pytest.raises(KeyError):
        get_yahoo_symbol("UNKNOWN")


@pytest.mark.parametrize(
    ("value", "expected"),
    [(1500.0, 1500), (0, 0), (None, 0), (float("nan"), 0)],
)
def test_to_volume_returns_an_integer(value, expected):
    assert to_volume(value) == expected
