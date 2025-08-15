FROM python:3.11-slim as base

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

ENV POETRY_HOME="/opt/poetry"
ENV PATH="$POETRY_HOME/bin:$PATH"

RUN apt-get update && apt-get install -y --no-install-recommends curl git && \
    curl -sSL https://install.python-poetry.org | python3 - && \
    apt-get purge -y --auto-remove curl && \
    rm -rf /var/lib/apt/lists/*

#-------------------------------------------------------------------------------

FROM base as python-deps

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN poetry install --no-interaction --no-ansi --no-root --without dev

#-------------------------------------------------------------------------------

FROM python-deps as final

WORKDIR /app

COPY alembic.ini .

COPY migrations ./migrations

COPY private.pem public.pem ./

COPY ./src ./src

EXPOSE 8000

CMD ["poetry", "run", "uvicorn", "src.salary_service.main:app", "--host", "0.0.0.0", "--port", "8000"]