from __future__ import annotations

from dataclasses import dataclass
from typing import List
import json
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, accuracy_score, brier_score_loss
from sklearn.linear_model import LogisticRegression
import joblib

from app.data.repos import SessionRepo, TaskRepo

MODEL_PATH = Path("models/model.pkl")
META_PATH = Path("models/metadata.json")


@dataclass
class TrainResult:
    auc: float | None
    accuracy: float
    brier: float


def build_dataset() -> pd.DataFrame:
    sessions = SessionRepo().list()
    tasks = {t.id: t for t in TaskRepo().list()}
    rows = []
    for s in sessions:
        t = tasks.get(s.task_id)
        if not t:
            continue
        rows.append({
            "task_id": s.task_id,
            "type": t.type,
            "priority": t.priority,
            "estimate_min": t.estimate_min,
            "planned_min": s.planned_min or t.estimate_min,
            "completed": 1 if s.outcome.value == "completed" else 0,
        })
    return pd.DataFrame(rows)


def train_model() -> TrainResult:
    df = build_dataset()
    if df.empty:
        return TrainResult(None, 0.0, 0.0)

    X = pd.get_dummies(df[["type", "priority", "estimate_min", "planned_min"]])
    y = df["completed"]

    split = int(len(df) * 0.8)
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    model = LogisticRegression(max_iter=200)
    model.fit(X_train, y_train)

    proba = model.predict_proba(X_test)[:, 1] if len(X_test) else []
    preds = model.predict(X_test) if len(X_test) else []

    auc = roc_auc_score(y_test, proba) if len(X_test) and len(set(y_test)) > 1 else None
    acc = accuracy_score(y_test, preds) if len(X_test) else 0.0
    brier = brier_score_loss(y_test, proba) if len(X_test) else 0.0

    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    META_PATH.write_text(json.dumps({"auc": auc, "accuracy": acc, "brier": brier}))

    return TrainResult(auc, acc, brier)


def load_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return None
