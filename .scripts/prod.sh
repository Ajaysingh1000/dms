#!/bin/sh
set -e

echo "Starting Django in production mode..."

# Apply database migrations
python manage.py migrate --noinput

# Collect static files
python manage.py collectstatic --noinput

# Start Gunicorn (ASGI)
exec gunicorn dms_backend.asgi:application \
    -k uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000 \
    --workers ${GUNICORN_WORKERS:-3} \
    --timeout 60 \
    --access-logfile - \
    --error-logfile -
