from typing import Annotated


from fastapi import APIRouter, HTTPException, Response, status, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserOut
from app.services.auth_service import register_user

router = APIRouter(prefix="/register", tags=["Register"])


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def register(
    user: UserCreate,
    db: Annotated[Session, Depends(get_db)],
):
    return register_user(db, user)
