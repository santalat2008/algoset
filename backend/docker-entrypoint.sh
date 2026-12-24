#!/bin/sh
set -e

python wait_for_db.py

if [ "${RUN_MIGRATIONS:-1}" = "1" ]; then
  python manage.py migrate --noinput
  python manage.py import_content || echo "WARNING: import_content failed; lessons were not updated."
  python manage.py collectstatic --noinput || true
fi

exec "$@"
