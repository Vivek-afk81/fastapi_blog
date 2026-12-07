from sqlalchems import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from backend.core.config import settings

engine=create_engine(
    settings.DATABASE_URL
)

SessionLocal=sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


#give us an access to a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    Base.metadata.create_all(bind=engine)