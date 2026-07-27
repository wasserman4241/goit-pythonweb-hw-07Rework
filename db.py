from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "university.db"
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(DATABASE_URL, echo=False)
DBSession = sessionmaker(bind=engine)
session = DBSession()
Base = declarative_base()
