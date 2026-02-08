from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field
from app.domain.models import TaskType, TaskStatus, SessionOutcome


class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    type: TaskType = TaskType.shallow
    estimate_min: int = 25
    priority: int = 3
    deadline_ts: Optional[datetime] = None
    status: TaskStatus = TaskStatus.backlog
    created_at: datetime = Field(default_factory=datetime.utcnow)


class WorkSession(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    task_id: int
    started_at: datetime
    ended_at: Optional[datetime] = None
    planned_min: Optional[int] = None
    actual_min: Optional[int] = None
    outcome: SessionOutcome
    note: Optional[str] = None
