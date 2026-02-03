from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core import security
from app.crud import item as item_crud
from app.crud import user as user_crud
from app.db.session import get_db
from app.schemas.item import Item, ItemCreate, ItemUpdate
from app.schemas.user import User

router = APIRouter()

@router.get("/", response_model=List[Item])
def read_items(
        db: Session = Depends(get_db),
        skip: int = 0,
        limit: int = 100,
        current_user: User = Depends(security.get_current_active_user),
) -> Any:
    """
    Retrieve items
    """
    if user_crud.is_superuser(current_user):
        items = item_crud.get_multi(db, skip=skip, limit=limit)
    else:
        items = item_crud.get_multi_by_owner (
            db,
            owner_id = current_user.id,
            skip=skip,
            limit=limit,
        )
    return items

@router.post("/", response_model=Item)
def create_item (
        *,
        db: Session = Depends(get_db),
        item_in: ItemCreate,
        current_user: User = Depends(security.get_current_active_user),
) -> Any:
    """
    Create new item
    """
    item = item_crud.create_with_owner (
        db=db,
        obj_in=item_in,
        owner_id=current_user.id,
    )
    return item

@router.put("/{id}", response_model=Item)
def update_item(
    *,
    db: Session = Depends(get_db),
    id: int,
    item_in: ItemUpdate,
    current_user: User = Depends(security.get_current_active_user),
) -> Any:
    """
    Update an item.
    """
    item = item_crud.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not user_crud.is_superuser(current_user) and (item.owner_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    item = item_crud.update(db, db_obj=item, obj_in=item_in)
    return item


@router.get("/{id}", response_model=Item)
def read_item(
        *,
        db: Session = Depends(get_db),
        id: int,
        current_user: User = Depends(security.get_current_user),
) -> Any:
    """
    GEt item by ID.
    """
    item = item_crud.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not user_crud.is_superuser(current_user) and (item.owner_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    return item

@router.delete("/{id}", response_model=Item)
def delete_item(
        *,
        db: Session = Depends(get_db),
        id: int,
        current_user: User = Depends(security.get_current_active_user),
) -> Any:
    """
    Delete an item.
    """
    item = item_crud.get(db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not user_crud.is_superuser(current_user) and (item.owner_id != current_user.id):
        raise HTTPException(status_code=400, detail="Not enough permissions")
    item = item_crud.remove(db, id=id)
    return item

























