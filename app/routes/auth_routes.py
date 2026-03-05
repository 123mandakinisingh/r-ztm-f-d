from fastapi import APIRouter
from app.services.auth_service import register_user, login_user
from app.utils.logger import Logger

logger = Logger(__name__).get()
router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(data: dict):
    logger.info(f"Register request for username: {data.get('username')}")
    return register_user(data)

@router.post("/login")
def login(data: dict):
    logger.info(f"Login request for email: {data.get('email')}")
    return login_user(data)