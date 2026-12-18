from app.core.security import hash_password
from sqlalchemy.orm import Session
from app.modules.users.models.user import User
from app.modules.users.repositories import user_repositories
from app.modules.users.exceptions import EmailAlreadyExistsException
from app.modules.users.schema.user import UserCreate
from app.modules.permissions_role.repositories.roles import get_user_role

def register_user(db: Session, data: UserCreate) -> User:

    existing_user = user_repositories.get_user_by_email(
        db,
        data.email
    )

    if existing_user:
        raise EmailAlreadyExistsException()
    role_id = get_user_role(db)
    
    data_dict = data.model_dump()

    data_dict["role_id"] = role_id
    
    data_dict["hashed_password"] = hash_password(data_dict["hashed_password"])
    user = User(
        **data_dict
    )

    created_user = user_repositories.create_user(db, user)

    db.commit()

    return created_user