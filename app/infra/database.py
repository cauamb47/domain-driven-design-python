from sqlalchemy import create_engine,text
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:postgres@localhost:5437/track_money"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_database():
    with engine.connect() as connection:
        connection.execute(text("CREATE SCHEMA IF NOT EXISTS authentication"))
        connection.commit()

def create_tables():
    Base.metadata.create_all(bind=engine)