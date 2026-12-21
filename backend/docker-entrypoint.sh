#!/bin/sh
set -e

# Wait for PostgreSQL
python wait_for_db.py

# Only the web container migrates and imports content (workers set RUN_MIGRATIONS=0).
if [ "${RUN_MIGRATIONS:-1}" = "1" ]; then
  python manage.py migrate --noinput
  # Sync Markdown lessons and graded problems from content/uz (idempotent).
  python manage.py import_content || echo "WARNING: import_content failed; lessons were not updated."
  python manage.py collectstatic --noinput || true
fi

exec "$@"
