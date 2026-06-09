# UST-pythonweb-hw-06

Homework 06

## Technologies

- Python
- PostgreSQL
- SQLAlchemy
- Alembic
- Faker
- Docker

## Run

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Apply migrations:

```bash
python -m alembic upgrade head
```

Seed database:

```bash
python seed.py
```

Run queries:

```bash
python my_select.py
```