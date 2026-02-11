from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DB_URL = "sqlite:///fintrack_main.db"

engine = create_engine(DB_URL, echo=False)
SessionFactory = sessionmaker(bind=engine)
BaseModel = declarative_base()
