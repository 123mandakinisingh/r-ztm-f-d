from passlib.context import CryptContext
from app.utils.logger import Logger

logger = Logger(__name__).get()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    logger.info("Hashing password")
    return pwd_context.hash(password)


def verify_password(plain_password, hashed_password):
    logger.info("Verifying password")
    return pwd_context.verify(plain_password, hashed_password)