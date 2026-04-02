from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.role import Role
from app.models.user import User
from app.models.user_role import UserRole
from app.schemas.role import RoleCreate, AssignRole
from app.utils.permissions import require_role


router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("/create")
def create_role(
    role: RoleCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role(["Admin"]))  # 🔥 secured
):
    existing = db.query(Role).filter(Role.name == role.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Role already exists")

    new_role = Role(name=role.name)
    db.add(new_role)
    db.commit()
    db.refresh(new_role)

    return {
        "message": "Role created",
        "role": new_role.name,
        "created_by": current_user.email
    }

@router.post("/assign")
def assign_role(
    data: AssignRole,
    db: Session = Depends(get_db),
    current_user=Depends(require_role(["Admin"]))  # 🔥 secured
):
    user = db.query(User).filter(User.id == data.user_id).first()
    role = db.query(Role).filter(Role.id == data.role_id).first()

    if not user or not role:
        raise HTTPException(status_code=404, detail="User or Role not found")

    # ❗ Prevent duplicate assignment
    existing = db.query(UserRole).filter(
        UserRole.user_id == user.id,
        UserRole.role_id == role.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Role already assigned")

    user_role = UserRole(user_id=user.id, role_id=role.id)
    db.add(user_role)
    db.commit()

    return {
        "message": "Role assigned successfully",
        "assigned_by": current_user.email
    }