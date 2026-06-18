from dataclasses import dataclass


@dataclass(frozen=True)
class Store:
    id: str
    slug: str
    name: str
    area: str
    address: str | None
    map_url: str | None
    price_min: int
    price_max: int
    styles: list[str]
    colors: list[str]
    tagline: str | None
    description: str | None

    @property
    def price_band(self) -> str:
        """
        20-30代の予算感に基づく

        - ¥     : ~ 10,000未満       気軽に買える価格帯 (ファストファッション)
        - ¥¥    : ~ 20,000未満       普通に手が出る価格帯 (大衆セレクトショップ)
        - ¥¥¥   : ~ 40,000未満       しっかり選んで買う価格帯 (中堅セレクトショップ)
        - ¥¥¥¥  : 40,000以上         贅沢、ご褒美価格帯 (ハイクラス)
        """
        if self.price_max < 10000:
            return "¥"
        if self.price_max < 20000:
            return "¥¥"
        if self.price_max < 40000:
            return "¥¥¥"
        return "¥¥¥¥"

    @property
    def price_range(self) -> str:
        return f"¥{self.price_min:,} - ¥{self.price_max:,}"
