from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.user_role import UserRole
from app.models.role import Role
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/{user_id}/roles")
def get_user_roles_api(
    user_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user) 
):
    roles = (
        db.query(Role.name)
        .join(UserRole, Role.id == UserRole.role_id)
        .filter(UserRole.user_id == user_id)
        .all()
    )

    return {
        "user_id": user_id,
        "roles": [r[0] for r in roles],
        "requested_by": current_user.email
    }