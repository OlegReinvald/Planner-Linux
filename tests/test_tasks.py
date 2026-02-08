from app.services.tasks import TaskService


def test_create_task():
    svc = TaskService()
    task = svc.create("Test task")
    assert task.id is not None
    assert task.title == "Test task"
