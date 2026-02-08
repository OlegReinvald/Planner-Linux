from datetime import datetime, timedelta
from app.data.repos import TaskRepo, SessionRepo
from app.ml.pipeline import load_model


class SuggestService:
    def __init__(self):
        self.tasks = TaskRepo()
        self.sessions = SessionRepo()

    def suggest_next(self):
        candidates = [t for t in self.tasks.list() if t.status == "active" or t.status == "backlog"]
        if not candidates:
            return None, ["Нет активных задач"]

        # cooldown: abandoned in last 90 minutes
        recent_abandons = {
            s.task_id for s in self.sessions.list()
            if s.outcome.value == "abandoned" and s.ended_at and s.ended_at > datetime.utcnow() - timedelta(minutes=90)
        }
        candidates = [t for t in candidates if t.id not in recent_abandons]
        if not candidates:
            return None, ["Все задачи на cooldown"]

        model = load_model()
        # simple heuristic if no model
        if not model:
            task = sorted(candidates, key=lambda t: (-t.priority, t.deadline_ts or datetime.max))[0]
            return task, ["По приоритету", "С учётом дедлайна"]

        # ML scoring fallback: pick first (placeholder, extend later)
        task = sorted(candidates, key=lambda t: (-t.priority, t.deadline_ts or datetime.max))[0]
        return task, ["ML‑оценка", "Приоритет", "Дедлайн"]
