from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.modules.stores.repository.store_repository import StoreRepository
from app.modules.stores.repository.impl.sqlalchemy_store_repository import (
    SqlAlchemyStoreRepository,
)
from app.modules.stores.usecase.get_store import GetStoreUseCase
from app.modules.stores.usecase.list_stores import ListStoresUseCase


def get_store_repository(db: Annotated[Session, Depends(get_db)]) -> StoreRepository:
    return SqlAlchemyStoreRepository(db)


def get_list_stores_usecase(
    repository: Annotated[StoreRepository, Depends(get_store_repository)],
) -> ListStoresUseCase:
    return ListStoresUseCase(repository)


def get_store_usecase(
    repository: Annotated[StoreRepository, Depends(get_store_repository)],
) -> GetStoreUseCase:
    return GetStoreUseCase(repository)
