from fastapi import Depends
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.authentication._user import _User
from app.authentication.user_repository import UserRepository, get_user_repository
from app.infra.database import get_db


class UserCreate(BaseModel):
    
    email: str
    name: str
    password: str


def post_user(body: UserCreate, user_repo: UserRepository = Depends(get_user_repository)):
    """
    Cria um novo usuário
    """
    user = _User(name=body.name, email=body.email, password=body.password)
    user_repo.create(user)
 
    return JSONResponse(
        status_code=201,
        content=None,
        headers={"Location": f"/users/{user.id}"},
    )
