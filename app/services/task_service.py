from app.config.database import SessionLocal
from app.models.task_model import Task
from app.utils.logger import Logger

class TaskService:
    def __init__(self):
        self.logger = Logger(self.__class__.__name__).get()

    def get_all_tasks(self):
        db = SessionLocal()
        return db.query(Task).all()

    def get_task(self, task_id):
        db = SessionLocal()
        return db.query(Task).filter(Task.id == task_id).first()

    def create_task(self, data):
        db = SessionLocal()
        task = Task(**data)
        db.add(task)
        db.commit()
        db.refresh(task)
        return task

    def update_task(self, task_id, data):
        db = SessionLocal()
        task = db.query(Task).filter(Task.id == task_id).first()

        for key, value in data.items():
            setattr(task, key, value)

        db.commit()
        db.refresh(task)
        return task

    def delete_task(self, task_id):
        db = SessionLocal()
        task = db.query(Task).filter(Task.id == task_id).first()

        db.delete(task)
        db.commit()

        return {"message": "Task deleted"}