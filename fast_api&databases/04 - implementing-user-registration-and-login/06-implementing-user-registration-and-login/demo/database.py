# Reference / checkpoint file — NOT a starter file to copy-paste from.
#
# Unchanged since Topic 3 — included here too so this folder is a
# complete, runnable checkpoint on its own. Replace "yourpassword" with
# your actual MySQL root password.

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

pw = os.getenv("password")
DATABASE_URL = f"mysql+pymysql://root:{pw}@localhost:3306/naija_backend"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

