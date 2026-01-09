from sqlalchemy.orm import Session
from .models import User
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"])

def create_user(db: Session, user):
    hashed_password = pwd_context.hash(user.password)

    db_user = User(
        name=user.name,
        email=user.email,
        password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
