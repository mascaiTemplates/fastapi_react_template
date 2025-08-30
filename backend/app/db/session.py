from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import create_engine

from backend.app.core.config import settings


Base = declarative_base()


engine = create_engine(settings.sync_database_url, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)


def get_db():
    database_session = SessionLocal()
    try:
        yield database_session
    finally:
        database_session.close()


