from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.db.database import Base, engine

from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.document import Document
from app.documents.routes import router as document_router

from app.auth.routes import router as auth_router
from app.roles.routes import router as role_router
from app.users.routes import router as user_router
from app.rag.routes import router as rag_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Financial Document RAG API")

app.include_router(auth_router)
app.include_router(role_router)
app.include_router(user_router)
app.include_router(document_router)
app.include_router(rag_router)

@app.get("/")
def root():
    return {"status": "ok", "service": "Financial Document RAG API"}

@app.get("/health")
def health(db: Session = Depends(get_db)):
    return {
        "status": "healthy",
        "database": "connected"
    }