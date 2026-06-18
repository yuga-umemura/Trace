from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from app.modules.stores.schema import StoreDetail, StoreSummary, to_detail, to_summary
from app.modules.stores.usecase.get_store import GetStoreUseCase
from app.modules.stores.usecase.list_stores import ListStoresUseCase
from app.modules.stores.dependencies import (
    get_list_stores_usecase,
    get_store_usecase,
)


router = APIRouter(prefix="/stores", tags=["stores"])


@router.get("", response_model=list[StoreSummary], response_model_by_alias=True)
def list_stores(
    usecase: Annotated[ListStoresUseCase, Depends(get_list_stores_usecase)],
) -> list[StoreSummary]:
    stores = usecase.execute()
    return [to_summary(s) for s in stores]


@router.get("/{slug}", response_model=StoreDetail, response_model_by_alias=True)
def get_store(
    slug: str, usecase: Annotated[GetStoreUseCase, Depends(get_store_usecase)]
):
    store = usecase.execute(slug)

    if store is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Store not found"
        )

    return to_detail(store)
