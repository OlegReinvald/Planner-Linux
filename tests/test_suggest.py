from app.services.tasks import TaskService
from app.services.suggest import SuggestService


def test_suggest_no_tasks():
    svc = SuggestService()
    task, reasons = svc.suggest_next()
    assert task is None
    assert reasons


def test_suggest_with_tasks():
    TaskService().create("Task A", priority=5, status="active")
    TaskService().create("Task B", priority=1, status="backlog")
    svc = SuggestService()
    task, _ = svc.suggest_next()
    assert task is not None
