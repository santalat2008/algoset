#!/bin/sh
set -e

# Wait for PostgreSQL
python wait_for_db.py

# Apply database migrations safely
python manage.py migrate --noinput

# Collect static files for Nginx
python manage.py collectstatic --noinput || true

exec "$@"

