import enum
import uuid

from sqlalchemy import ARRAY, UUID, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from app.infrastructure.db.base import Base


class PriceBand(str, enum.Enum):
    LOW = "Low"
    MIDDLE = "Middle"
    HIGH = "High"


class StoreModel(Base):
    __tablename__ = "stores"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )

    slug: Mapped[str] = mapped_column(String, unique=True, index=True)

    name: Mapped[str] = mapped_column(String)

    area: Mapped[str] = mapped_column(String)

    address: Mapped[str | None] = mapped_column(String, nullable=True)

    map_url: Mapped[str | None] = mapped_column(String, nullable=True)

    price_min: Mapped[str] = mapped_column(Integer)

    price_max: Mapped[str] = mapped_column(Integer)

    styles: Mapped[list[str]] = mapped_column(ARRAY(String))

    colors: Mapped[list[str]] = mapped_column(ARRAY(String))

    tagline: Mapped[str | None] = mapped_column(String(140), nullable=True)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)
