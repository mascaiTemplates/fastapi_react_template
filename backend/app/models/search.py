from sqlalchemy import Column, Integer, String, DateTime, func
from backend.app.db.session import Base


class SearchRequest(Base):
    __tablename__ = "search_requests"

    id = Column(Integer, primary_key=True, index=True)
    query = Column(String(512), nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())


