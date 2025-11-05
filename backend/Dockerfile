FROM python:3.13-slim

# Create the virtual environment in a directory separate from the application code,
# to prevent accidentally overriding the container's environment
# when mounting the project directory that contains a local `.venv` directory.
RUN --mount=from=ghcr.io/astral-sh/uv,source=/uv,target=/bin/uv \
    uv venv /opt/venv

ENV UV_PROJECT_ENVIRONMENT=/opt/venv
ENV PATH="/opt/venv/bin:$PATH"

RUN --mount=from=ghcr.io/astral-sh/uv,source=/uv,target=/bin/uv \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync

WORKDIR /app

COPY main.py .

CMD ["fastapi", "run"]
