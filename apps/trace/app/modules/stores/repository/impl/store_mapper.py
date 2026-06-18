from app.infrastructure.db.models.store import StoreModel
from app.modules.stores.domain.stores import Store


def to_entity(model: StoreModel) -> Store:
    return Store(
        id=str(model.id),
        slug=model.slug,
        name=model.name,
        area=model.area,
        address=model.address,
        map_url=model.map_url,
        price_min=int(model.price_min),
        price_max=int(model.price_max),
        styles=model.styles,
        colors=model.colors,
        tagline=model.tagline,
        description=model.description,
    )
