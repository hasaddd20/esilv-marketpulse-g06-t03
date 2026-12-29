import pytest

from providers.bloomberg_provider import fetch_bloomberg_prices


def test_fetch_bloomberg_prices_unknown_ticker_raises_clear_error():
    with pytest.raises(ValueError, match="No Bloomberg identifier mapped for MSFT"):
        fetch_bloomberg_prices("MSFT")
