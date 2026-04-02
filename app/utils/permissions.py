from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.user_role import UserRole
from app.models.role import Role
from app.utils.dependencies import get_current_user


def get_user_roles(user_id: int, db: Session):
    roles = (
        db.query(Role.name)
        .join(UserRole, Role.id == UserRole.role_id)
        .filter(UserRole.user_id == user_id)
        .all()
    )
    return [r[0] for r in roles]


def require_role(required_roles: list):
    def role_checker(current_user=Depends(get_current_user),
                     db: Session = Depends(get_db)):

        roles = get_user_roles(current_user.id, db)

        if not any(role in required_roles for role in roles):
            raise HTTPException(status_code=403, detail="Access denied")

        return current_user

    return role_checker