# ---- build stage ----
FROM python:3.11-slim AS build

WORKDIR /app
COPY app/requirements.txt .

# Upgrade pip and install dependencies (added 'cryptography')
RUN python -m pip install --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt cryptography

# ---- final stage ----
FROM python:3.11-slim

# Install netcat for DB connection wait
RUN apt-get update && apt-get install -y netcat-openbsd && rm -rf /var/lib/apt/lists/*

# create non-root user
RUN useradd --create-home --shell /bin/bash appuser \
 && mkdir -p /app /var/log/app \
 && chown -R appuser:appuser /app /var/log/app

WORKDIR /app

# Copy installed Python packages from build stage
COPY --from=build /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages

# Copy your app files
COPY app /app
COPY app/entrypoint.sh /app/entrypoint.sh

RUN chmod +x /app/entrypoint.sh \
 && chown -R appuser:appuser /app /var/log/app

USER appuser
ENV PYTHONUNBUFFERED=1
EXPOSE 8000

CMD ["/app/entrypoint.sh"]
