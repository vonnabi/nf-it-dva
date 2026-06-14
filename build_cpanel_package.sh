#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"
DIST_DIR="$ROOT_DIR/dist"
STAGE_DIR="$DIST_DIR/.cpanel-build"
ARCHIVE="$DIST_DIR/nf-it-cpanel.zip"
PYTHON_BIN="${PYTHON_BIN:-$ROOT_DIR/venv/bin/python}"

rm -rf "$STAGE_DIR" "$ARCHIVE"
mkdir -p "$STAGE_DIR"

DJANGO_DEBUG=0 \
DJANGO_SECRET_KEY='package-build-secret-not-used-on-server' \
DJANGO_ALLOWED_HOSTS='precise-orange-panther.31-22-7-249.cpanel.site' \
DJANGO_CSRF_TRUSTED_ORIGINS='https://precise-orange-panther.31-22-7-249.cpanel.site' \
"$PYTHON_BIN" "$ROOT_DIR/manage.py" collectstatic --noinput

rsync -a "$ROOT_DIR/" "$STAGE_DIR/" \
  --exclude '.DS_Store' \
  --exclude '.git/' \
  --exclude '.playwright-cli/' \
  --exclude '__pycache__/' \
  --exclude '*.pyc' \
  --exclude 'dist/' \
  --exclude 'output/' \
  --exclude 'venv/' \
  --exclude 'start.command'

(
  cd "$STAGE_DIR"
  "$PYTHON_BIN" manage.py shell -c "
from django.contrib.auth.hashers import make_password
from django.contrib.sessions.models import Session
from accounts.models import User
from assistant.models import AISettings
User.objects.update(password=make_password(None))
Session.objects.all().delete()
ai = AISettings.load()
ai.api_key = ''
ai.openai_api_key = ''
ai.save(update_fields=['api_key', 'openai_api_key'])
"
)

find "$STAGE_DIR" -type d -name '__pycache__' -prune -exec rm -rf {} +
find "$STAGE_DIR" -type f -name '*.pyc' -delete

(
  cd "$STAGE_DIR"
  zip -qr "$ARCHIVE" .
)

rm -rf "$STAGE_DIR"
printf 'Created: %s\n' "$ARCHIVE"
