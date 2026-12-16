from app.core.security import password_hash
from sqlalchemy.orm import Session
from app.modules.users.models import User
from app.modules.users import repository
from app.modules.users.exceptions import UserAlreadyExistsException
from app.modules.users.schema.user import UserCreate



def register_user(db: Session, data: UserCreate) -> User:

    existing_user = repository.get_user_by_email(
        db,
        data.email
    )

    if existing_user:
        raise UserAlreadyExistsException()

    data.hashed_password = password_hash(data.hashed_password)
    
    data_dict = data.model_dump(exclude=None)
    

    user = User(
        **data_dict
    )

    created_user = repository.create_user(db, user)

    db.commit()

    return created_user