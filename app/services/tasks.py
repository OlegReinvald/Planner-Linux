from datetime import datetime
from app.domain.models import ValidationError, TaskStatus
from app.data.models import Task
from app.data.repos import TaskRepo


class TaskService:
    def __init__(self):
        self.repo = TaskRepo()

    def create(self, title: str, type: str = "shallow", estimate_min: int = 25, priority: int = 3,
               deadline_ts=None, status: str = "backlog") -> Task:
        if not title:
            raise ValidationError("title required")
        if not (1 <= priority <= 5):
            raise ValidationError("priority must be 1-5")
        task = Task(
            title=title,
            type=type,
            estimate_min=estimate_min,
            priority=priority,
            deadline_ts=deadline_ts,
            status=status,
            created_at=datetime.utcnow(),
        )
        return self.repo.create(task)

    def list(self, status: str | None = None):
        return self.repo.list(status)
