# Planner-Linux

Offline Linux desktop task planner with local ML suggestions.

## Stack
- Python 3.11+
- PySide6 (UI)
- SQLModel + SQLite (data)
- Alembic (migrations)
- scikit-learn + pandas + joblib (ML)
- pytest, ruff

## Dev setup
```
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
python -m app.main
```

## Structure
```
app/
  ui/
  services/
  domain/
  data/
  ml/
  utils/
models/         # model.pkl + metadata.json
logs/
```
