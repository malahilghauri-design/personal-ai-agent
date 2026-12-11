#!/bin/bash
# Start Malahil's personal AI agent.
# First time: create the virtual environment and install the packages (see README.md).
set -e
cd "$(dirname "$0")"
if [ ! -d .venv ]; then
  python3 -m venv .venv
  .venv/bin/pip install -r requirements.txt
fi
.venv/bin/python app.py
