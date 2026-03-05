import jwt
from datetime import datetime, timedelta
from app.utils.logger import Logger

logger = Logger(__name__).get()

SECRET_KEY = "secret123"
ALGORITHM = "HS256"

def create_token(data: dict):
    logger.info(f"Creating JWT token for user: {data.get('email')}")
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(hours=2)

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    logger.info(f"JWT token created successfully")

    return token