# Tools for Malahil's personal AI agent.
# Every tool only reads or writes inside the workspace. Nothing is sent anywhere.
# Drafting an email only saves a file. It never sends an email.

import re
from datetime import datetime, timezone, timedelta
from pathlib import Path

import config

# Folders the agent will never search (too big or private).
SKIP_DIRS = {".venv", "__pycache__", ".git", "node_modules", ".cache"}
# Only plain text files are searched.
TEXT_SUFFIXES = {".md", ".txt", ".py", ".json", ".csv", ".html", ".yaml", ".yml"}

PKT = timezone(timedelta(hours=5))


def _safe_path(base, name):
    """Resolve a path and make sure it stays inside base. Returns None if not."""
    path = (base / name).resolve()
    if base.resolve() not in path.parents and path != base.resolve():
        return None
    return path


def list_notes():
    """List the notes files available in your_files."""
    files = sorted(p.name for p in config.NOTES_DIR.glob("Notes-*.md"))
    if not files:
        return "No notes files found."
    return "Notes files:\n" + "\n".join("- " + f for f in files)


def read_note(filename):
    """Read one notes file from your_files. Give the file name, e.g. Notes-Analyze-Data-to-Answer-Questions.md"""
    path = _safe_path(config.NOTES_DIR, filename)
    if path is None or not path.is_file():
        return f"Could not find that file. Use list_notes to see the available files."
    text = path.read_text(encoding="utf-8", errors="ignore")
    if len(text) > 12000:
        text = text[:12000] + "\n... (file cut off, it is very long)"
    return text


def search_workspace(query, folder=""):
    """Search for a word or phrase in your workspace files. Returns matching lines."""
    base = _safe_path(config.WORKSPACE, folder) if folder else config.WORKSPACE
    if base is None or not base.is_dir():
        return "That folder does not exist."
    query_lower = query.lower()
    hits = []
    for path in base.rglob("*"):
        if len(hits) >= 20:
            break
        if not path.is_file():
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for line in text.splitlines():
            if query_lower in line.lower():
                hits.append(f"{path.relative_to(config.WORKSPACE)}: {line.strip()[:200]}")
                if len(hits) >= 20:
                    break
    if not hits:
        return f"Nothing found for '{query}'."
    return "\n".join(hits)


def draft_email(to, subject, body):
    """Save an email draft as a file. It is only a draft, it is never sent."""
    config.DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(PKT).strftime("%Y-%m-%d_%H%M")
    safe_subject = re.sub(r"[^A-Za-z0-9_-]+", "-", subject.strip())[:40].strip("-")
    filename = f"{stamp}_{safe_subject or 'email'}.md"
    path = config.DRAFTS_DIR / filename
    path.write_text(
        f"To: {to}\nSubject: {subject}\nDate: {datetime.now(PKT).strftime('%Y-%m-%d %H:%M')} PKT\n\n{body}\n",
        encoding="utf-8",
    )
    return f"Draft saved. Open it to review before sending: {path}"


def add_reminder(text, when=""):
    """Save a reminder in reminders.md."""
    line = f"- [ ] {text}"
    if when:
        line += f" (when: {when})"
    line += f" — added {datetime.now(PKT).strftime('%Y-%m-%d %H:%M')} PKT\n"
    with open(config.REMINDERS_FILE, "a", encoding="utf-8") as f:
        f.write(line)
    return f"Reminder saved: {text}"


def current_time():
    """Current date and time in Pakistan (PKT)."""
    now = datetime.now(PKT)
    return now.strftime("%A, %d %B %Y, %I:%M %p PKT")


# Tool descriptions for Groq function calling (OpenAI style).
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_notes",
            "description": "List Malahil's Coursera notes files.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_note",
            "description": "Read one notes file from the your_files folder.",
            "parameters": {
                "type": "object",
                "properties": {
                    "filename": {"type": "string", "description": "File name, e.g. Notes-Analyze-Data-to-Answer-Questions.md"},
                },
                "required": ["filename"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_workspace",
            "description": "Search for a word or phrase in workspace files and return matching lines.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Word or phrase to search for"},
                    "folder": {"type": "string", "description": "Optional subfolder inside the workspace, e.g. fellowships"},
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "draft_email",
            "description": "Save an email draft as a file. It is only saved, never sent.",
            "parameters": {
                "type": "object",
                "properties": {
                    "to": {"type": "string", "description": "Recipient email address"},
                    "subject": {"type": "string", "description": "Email subject"},
                    "body": {"type": "string", "description": "Email body text"},
                },
                "required": ["to", "subject", "body"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "add_reminder",
            "description": "Save a reminder in reminders.md.",
            "parameters": {
                "type": "object",
                "properties": {
                    "text": {"type": "string", "description": "What to be reminded about"},
                    "when": {"type": "string", "description": "When, e.g. 14 Dec 2026 morning"},
                },
                "required": ["text"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "current_time",
            "description": "Current date and time in Pakistan (PKT).",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]

FUNCTIONS = {
    "list_notes": lambda **kw: list_notes(),
    "read_note": read_note,
    "search_workspace": search_workspace,
    "draft_email": draft_email,
    "add_reminder": add_reminder,
    "current_time": lambda **kw: current_time(),
}
