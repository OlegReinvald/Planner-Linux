from datetime import datetime
from typing import List, Optional
from sqlmodel import select
from app.data.models import Task, WorkSession
from app.data.db import get_session


class TaskRepo:
    def create(self, task: Task) -> Task:
        with get_session() as s:
            s.add(task)
            s.commit()
            s.refresh(task)
            return task

    def list(self, status: Optional[str] = None) -> List[Task]:
        with get_session() as s:
            stmt = select(Task)
            if status:
                stmt = stmt.where(Task.status == status)
            return list(s.exec(stmt))

    def get(self, task_id: int) -> Optional[Task]:
        with get_session() as s:
            return s.get(Task, task_id)

    def update(self, task: Task) -> Task:
        with get_session() as s:
            s.add(task)
            s.commit()
            s.refresh(task)
            return task


class SessionRepo:
    def create(self, session: WorkSession) -> WorkSession:
        with get_session() as s:
            s.add(session)
            s.commit()
            s.refresh(session)
            return session

    def list(self) -> List[WorkSession]:
        with get_session() as s:
            return list(s.exec(select(WorkSession)))
