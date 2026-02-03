from sqlalchemy.orm import Session
from app.core.config import settings
from app.core.security import get_password_hash
from app.crud.user import user as user_crud
from app.models.user import User

def init_db(db: Session) -> None:
    """Initialize the database with first superuser"""
    # Check if superuser exists
    user = user_crud.get_by_email(db, email=settings.FIRST_SUPERUSER)

    if not user:
        user_in = {
            "email": settings.FIRST_SUPERUSER,
            "full_name" : "Initial Superuser",
            "password": get_password_hash(settings.FIRST_SUPERUSER),
            "is_superuser" : True
        }

        user_crud.create(db, obj_in=user_in)
        print("✅ Superuser created successfully!")
    else:
        print("✅ Superuser already exists")

