from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel

from app.modules.stores.domain.stores import Store


class StoreSummary(BaseModel):
    """カード表示用"""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    id: str
    slug: str
    name: str
    area: str
    price_band: str
    styles: list[str]
    colors: list[str]
    tagline: str | None


class StoreDetail(StoreSummary):
    """詳細ページ用"""

    address: str | None
    map_url: str | None
    price_min: int
    price_max: int
    price_range: str
    description: str | None


def to_summary(entity: Store) -> StoreSummary:
    return StoreSummary(
        id=entity.id,
        slug=entity.slug,
        name=entity.name,
        area=entity.area,
        price_band=entity.price_band,
        styles=entity.styles,
        colors=entity.colors,
        tagline=entity.tagline,
    )


def to_detail(entity: Store) -> StoreDetail:
    return StoreDetail(
        id=entity.id,
        slug=entity.slug,
        name=entity.name,
        area=entity.area,
        price_band=entity.price_band,
        styles=entity.styles,
        colors=entity.colors,
        tagline=entity.tagline,
        address=entity.address,
        map_url=entity.map_url,
        price_min=entity.price_min,
        price_max=entity.price_max,
        price_range=entity.price_range,
        description=entity.description,
    )
