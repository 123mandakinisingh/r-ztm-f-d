from fastapi import APIRouter, Depends
from app.services.task_service import TaskService
from app.dependencies.auth_dependency import get_current_user
from app.utils.logger import Logger

logger = Logger(__name__).get()
router = APIRouter(prefix="/tasks", tags=["Tasks"])

service = TaskService()

@router.get("/")
def get_tasks(user=Depends(get_current_user)):
    logger.info(f"Get all tasks request from user: {user.get('email')}")
    return service.get_all_tasks(user.get("user_id"))

@router.get("/{task_id}")
def get_task(task_id: int, user=Depends(get_current_user)):
    logger.info(f"Get task {task_id} request from user: {user.get('email')}")
    return service.get_task(task_id)

@router.post("/")
def create_task(data: dict, user=Depends(get_current_user)):
    data["user_id"] = user.get("user_id")
    logger.info(f"Create task request from user: {user.get('email')} with data: {data}")
    return service.create_task(data)

@router.put("/{task_id}")
def update_task(task_id: int, data: dict, user=Depends(get_current_user)):
    logger.info(f"Update task {task_id} request from user: {user.get('email')} with data: {data}")
    return service.update_task(task_id, data)

@router.delete("/{task_id}")
def delete_task(task_id: int, user=Depends(get_current_user)):
    logger.info(f"Delete task {task_id} request from user: {user.get('email')}")
    return service.delete_task(task_id)