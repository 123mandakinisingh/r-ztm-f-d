from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.config.database import SessionLocal
from app.models.user_model import User
from app.utils.password_handler import hash_password, verify_password
from app.utils.jwt_handler import create_token
from app.utils.logger import Logger

logger = Logger(__name__).get()


def register_user(data: dict):

    db: Session = SessionLocal()

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    logger.info(f"Attempting to register user: {username} with email: {email}")

    # check if user already exists
    existing_user = db.query(User).filter(
        (User.email == email) | (User.username == username)
    ).first()

    if existing_user:
        logger.warning(f"Registration failed: User already exists for email: {email}")
        raise HTTPException(status_code=400, detail="User already exists")

    hashed_password = hash_password(password)

    new_user = User(
        username=username,
        email=email,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    logger.info(f"User registered successfully: {username} (ID: {new_user.id})")

    return {
        "message": "User registered successfully",
        "user_id": new_user.id
    }


def login_user(data: dict):

    db: Session = SessionLocal()

    email = data.get("email")
    password = data.get("password")

    logger.info(f"Login attempt for email: {email}")

    user = db.query(User).filter(User.email == email).first()

    if not user:
        logger.warning(f"Login failed: User not found for email: {email}")
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(password, user.password):
        logger.warning(f"Login failed: Invalid password for email: {email}")
        raise HTTPException(status_code=401, detail="Invalid password")

    token = create_token({
        "user_id": user.id,
        "email": user.email
    })

    logger.info(f"Login successful for email: {email} (User ID: {user.id})")

    return {
        "access_token": token,
        "token_type": "bearer"
    }