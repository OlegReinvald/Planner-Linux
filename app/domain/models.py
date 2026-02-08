from enum import Enum
from typing import Optional
from datetime import datetime


class TaskType(str, Enum):
    deep = "deep"
    shallow = "shallow"
    admin = "admin"


class TaskStatus(str, Enum):
    active = "active"
    backlog = "backlog"
    done = "done"
    archived = "archived"


class SessionOutcome(str, Enum):
    stopped = "stopped"
    completed = "completed"
    abandoned = "abandoned"


class ValidationError(Exception):
    pass


class ActiveSessionError(Exception):
    pass
