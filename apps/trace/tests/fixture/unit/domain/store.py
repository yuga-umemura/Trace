import pytest
from app.modules.stores.domain.stores import Store


def make_store(price_min: int, price_max: int) -> Store:
    return Store(
        id="test",
        slug="test",
        name="Test",
        area="Test",
        address=None,
        map_url=None,
        price_min=price_min,
        price_max=price_max,
        styles=[],
        colors=[],
        tagline=None,
        description=None,
    )


class TestPriceBand:
    @pytest.mark.parametrize(
        "price_max, expected",
        [
            # ¥ の範囲
            (3000, "¥"),
            (9999, "¥"),
            # ¥¥ の範囲
            (10000, "¥¥"),
            (15000, "¥¥"),
            (19999, "¥¥"),
            # ¥¥¥ の範囲
            (20000, "¥¥¥"),
            (30000, "¥¥¥"),
            (39999, "¥¥¥"),
            # ¥¥¥¥ の範囲
            (40000, "¥¥¥¥"),
            (100000, "¥¥¥¥"),
        ],
    )
    def test_price_band_by_price_max(self, price_max: int, expected: str):
        store = make_store(price_min=price_max, price_max=price_max)
        assert store.price_band == expected


class TestPriceRange:
    def test_formats_with_comma_separator(self):
        store = make_store(price_min=8000, price_max=25000)
        assert store.price_range == "¥8,000 - ¥25,000"
