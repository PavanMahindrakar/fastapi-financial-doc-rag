from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.db.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    company_name = Column(String)
    document_type = Column(String)  # invoice, report, contract
    file_path = Column(String)
    uploaded_by = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)