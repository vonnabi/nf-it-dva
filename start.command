#!/bin/bash
# NEV-IT — первый запуск и старт сервера на :8000
cd "$(dirname "$0")"
if [ ! -d venv ]; then python3 -m venv venv; fi
source venv/bin/activate
pip install -q -r requirements.txt
python manage.py makemigrations accounts core services blog tasks assistant
python manage.py migrate
python manage.py seed
echo ""
echo "=== Сервер запускается: http://127.0.0.1:8000 (кабинет: /cabinet/, admin/admin123) ==="
python manage.py runserver
