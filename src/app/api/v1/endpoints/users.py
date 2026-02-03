from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.sql import crud

from app.core import security
from app.crud import user as user_crud
from app.db.session import get_db
from app.schemas.user import User, UserCreate, UserUpdate

router = APIRouter()

@router.get("/", response_model=List[User])
def read_users(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(security.get_current_active_superuser),
) -> Any:
    """
    Retrieve users.
    """
    users = user_crud.get_multi(db, skip=skip, limit=limit)
    return users

@router.post("/", response_model=User)
def create_user(
        *,
        db: Session = Depends(get_db),
        user_in: UserCreate,
        current_user: User = Depends(security.get_current_active_superuser),
) -> Any:
    """
    Create new user.
    """
    user = user_crud.get.by_email(db, email=user_in.email)
    if user:
        raise HTTPException(status_code=400, detail="User already exists",

        )
    usser = user_crud.create(db, obj_in=user_in)
    return usser


@router.get("/me", response_model=User)
def read_user_me (
        current_user: User = Depends(security.get_current_active_user),
) -> Any:
    """
    Get current user.
    """
    return current_user

@router.put("/me", response_model=User)
def update_user_me (
        *,
        db: Session = Depends(get_db),
        user_in: UserUpdate,
        current_user: User = Depends(security.get_current_user),
) -> Any:
    """
    Update own user.
    """
    if user_in.password:
        hashed_password = security.get_password_hash(user_in.password)
        delattr(user_in, "password")
        user_in.hashed_password = hashed_password

    user = user_crud.update(db, db_obj=current_user, obj_in=user_in)
    return user

