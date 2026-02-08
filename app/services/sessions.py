from datetime import datetime
from app.domain.models import ActiveSessionError, SessionOutcome
from app.data.models import WorkSession
from app.data.repos import SessionRepo


class SessionService:
    def __init__(self):
        self.repo = SessionRepo()
        self._active_session: WorkSession | None = None

    def start(self, task_id: int, planned_min: int | None = None):
        if self._active_session:
            raise ActiveSessionError("session already active")
        session = WorkSession(
            task_id=task_id,
            started_at=datetime.utcnow(),
            planned_min=planned_min,
            outcome=SessionOutcome.stopped,
        )
        self._active_session = self.repo.create(session)
        return self._active_session

    def stop(self, outcome: SessionOutcome, note: str | None = None):
        if not self._active_session:
            raise ActiveSessionError("no active session")
        s = self._active_session
        s.ended_at = datetime.utcnow()
        s.actual_min = int((s.ended_at - s.started_at).total_seconds() / 60)
        s.outcome = outcome
        s.note = note
        self.repo.create(s)
        self._active_session = None
        return s
