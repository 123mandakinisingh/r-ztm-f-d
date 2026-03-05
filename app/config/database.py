from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv
from app.utils.logger import Logger

logger = Logger(__name__).get()
load_dotenv()  

DB_HOST = os.environ["HOST"]
DB_USER = os.environ["USERNAME"]
DB_PASS = os.environ["PASSWORD"]
DB_DATABASE = os.getenv("DATABASE_NAME")

logger.info(f"Connecting to database: {DB_HOST}/{DB_DATABASE}")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_DATABASE}"

engine = create_engine(DATABASE_URL)

logger.info("Database engine created successfully")

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

logger.info("SessionLocal configured")

Base = declarative_base()