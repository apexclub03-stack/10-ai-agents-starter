#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
echo "Starting MARVEL AI Web UI..."
echo "Open: http://127.0.0.1:8000"
echo
python3 web_app.py
