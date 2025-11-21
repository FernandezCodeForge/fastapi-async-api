FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1         POETRY_VERSION=1.8.3         PORT=8000

WORKDIR /app

RUN pip install --no-cache-dir poetry==${POETRY_VERSION}

COPY pyproject.toml README.md ./

RUN poetry install --no-root --without dev

COPY . .

EXPOSE 8000

CMD ["poetry", "run", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
