
from sqlalchemy.orm import Session
from app.authentication._user import _User
from fastapi import Depends
from app.infra.database import get_db

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, user: _User):

        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user


def get_user_repository(db: Session = Depends(get_db)) -> UserRepository: 
    """
    Dependency to get a UserRepository instance.
    """
    return UserRepository(db)