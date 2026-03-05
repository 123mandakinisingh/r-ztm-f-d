from fastapi import FastAPI
from app.routes import auth_routes, task_routes
from app.utils.logger import Logger

logger = Logger(__name__).get()

app = FastAPI(
    title="Task Manager API"
)

logger.info("Initializing FastAPI application")
app.include_router(auth_routes.router)
logger.info("Auth routes included")
app.include_router(task_routes.router)
logger.info("Task routes included")