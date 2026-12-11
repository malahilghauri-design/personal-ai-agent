# Personal AI Agent — settings

import os
from pathlib import Path

# Your workspace folder. All tools stay inside this folder.
WORKSPACE = Path.home() / "workspace"

# Where your Coursera notes and other files live.
NOTES_DIR = WORKSPACE / "your_files"

# Where email drafts and reminders are saved (inside this project).
BASE_DIR = Path(__file__).resolve().parent
DRAFTS_DIR = BASE_DIR / "drafts"
REMINDERS_FILE = BASE_DIR / "reminders.md"

# Groq API key. Read from the environment (or from a .env file).
# Never write your real key in this file.
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "").strip()

# Free Groq model. Change only if Groq retires this model.
MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile").strip()

# Web server settings. 0.0.0.0 means your phone on the same Wi-Fi can reach it.
HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "5000"))
