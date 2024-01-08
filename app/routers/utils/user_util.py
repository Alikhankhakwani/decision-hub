from sqlalchemy.orm import Session

from models.db_models.user import User

from models.schema_models.user import UserCreate

from sqlalchemy.orm.exc import NoResultFound


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(User).offset(skip).limit(limit).all()


def delete_user_by_id(db: Session, id: int):
    try:
        user = db.query(User).filter(User.id == id).one()
        db.delete(user)
        db.commit()
        db.refresh(user)
    except NoResultFound:
        pass
    return


def create_user(db: Session, user: UserCreate):
    db_user = User(email=user.email, role=user.role, uuid=user.uuid)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
