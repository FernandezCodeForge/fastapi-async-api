from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import insert, select, update, delete

from src.core.db import database, items
from src.core.security import validate_token
from src.schemas.item import ItemCreate, ItemOut, ItemUpdate

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=List[ItemOut])
async def list_items(username: str = Depends(validate_token)) -> list[ItemOut]:  # noqa: ARG001
    query = select(items)
    rows = await database.fetch_all(query)
    return [ItemOut.model_validate(dict(row)) for row in rows]


@router.post("/", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
async def create_item(
    payload: ItemCreate,
    username: str = Depends(validate_token),  # noqa: ARG001
) -> ItemOut:
    query = (
        insert(items)
        .values(title=payload.title, description=payload.description)
        .returning(items)
    )
    row = await database.fetch_one(query)
    assert row is not None
    return ItemOut.model_validate(dict(row))


@router.get("/{item_id}", response_model=ItemOut)
async def get_item(
    item_id: int,
    username: str = Depends(validate_token),  # noqa: ARG001
) -> ItemOut:
    query = select(items).where(items.c.id == item_id)
    row = await database.fetch_one(query)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item não encontrado.")
    return ItemOut.model_validate(dict(row))


@router.put("/{item_id}", response_model=ItemOut)
async def update_item(
    item_id: int,
    payload: ItemUpdate,
    username: str = Depends(validate_token),  # noqa: ARG001
) -> ItemOut:
    query = (
        update(items)
        .where(items.c.id == item_id)
        .values(title=payload.title, description=payload.description)
        .returning(items)
    )
    row = await database.fetch_one(query)
    if row is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item não encontrado.")
    return ItemOut.model_validate(dict(row))


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(
    item_id: int,
    username: str = Depends(validate_token),  # noqa: ARG001
) -> None:
    query = delete(items).where(items.c.id == item_id)
    result = await database.execute(query)
    if result == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item não encontrado.")
