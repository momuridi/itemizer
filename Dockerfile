FROM python:3.12-slim AS builder
ENV PIP_NO_CACHE_DIR=1 \
    POETRY_VIRTUALENVS_CREATE=false

RUN pip install "poetry>=2.0.0"

WORKDIR /app
COPY pyproject.toml poetry.lock README.md ./
COPY itemizer ./itemizer

# Install runtime dependencies without installing the root package via Poetry
RUN poetry install --only main --no-root \
    && poetry build -f wheel

FROM python:3.12-slim AS runtime
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin/uvicorn /usr/local/bin/uvicorn
COPY --from=builder /app/dist/*.whl /tmp/

RUN pip install --no-cache-dir --no-deps /tmp/*.whl && rm -rf /tmp/*.whl

EXPOSE 8000
CMD ["itemizer-app"]