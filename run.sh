#!/bin/sh
set -eu
cd "$(dirname "$0")"
if ! command -v python3.12 >/dev/null; then
  echo 'Установите Python 3.12 с Tkinter. Нужна команда python3.12.' >&2
  exit 1
fi
exec python3.12 run.py "$@"
