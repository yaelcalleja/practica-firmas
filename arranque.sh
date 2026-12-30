#!/bin/sh
set -e
python manage.py migrate --noinput
python manage.py crear_demo
exec gunicorn config.wsgi --bind 0.0.0.0:8000
