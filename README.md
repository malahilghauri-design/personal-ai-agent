# Malahil's Personal AI Agent

A small, private AI assistant that runs on your own laptop. It uses the free Groq
API, so it is fast and costs nothing. It can read your notes, search your project
files, save email drafts, and save reminders. It never sends an email and never
pays for anything.

## What you need

- A laptop with Python 3.10 or newer.
- A free Groq API key (takes about 2 minutes, no card needed).
- Your phone and laptop on the same Wi-Fi, if you want to open it on your phone.

## Step 1: Get your free Groq API key

1. Open https://console.groq.com in your browser.
2. Sign up with your Google account (or make an account with your email).
3. On the left menu, click **API Keys**.
4. Click **Create API Key**, give it any name, and click **Create**.
5. Copy the key. It starts with `gsk_`. Keep it private, like a password.

## Step 2: Install the app

Open a terminal in this folder and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, the second line is `.venv\Scripts\activate` instead.

## Step 3: Add your key

```bash
cp .env.example .env
```

Open the new `.env` file and replace `your_free_groq_api_key_here` with the key
you copied in Step 1. Save the file. Never share this file and never upload it
to GitHub.

## Step 4: Start it

```bash
bash run.sh
```

Or, with the virtual environment already active:

```bash
python app.py
```

Then open http://localhost:5000 in your browser.

## Use it on your phone

1. Make sure your phone and laptop are on the same Wi-Fi.
2. Find your laptop's IP address. On Linux, run `hostname -I` in a terminal.
   On Windows, run `ipconfig` and look for IPv4 Address.
3. On your phone browser, open `http://<your-laptop-IP>:5000`,
   for example `http://192.168.1.5:5000`.
4. Keep the app running on your laptop while you use it from your phone.

## What the agent can do

- **Read your notes**: "What is in my Analyze Data notes?"
- **Search your files**: "Find where I wrote about RAGuard."
- **Draft an email**: "Draft an email to Prof. Pasupa asking for the acceptance letter."
  The draft is only saved in the `drafts/` folder. It is never sent. You read it
  and send it yourself.
- **Save a reminder**: "Remind me to submit the TEDx form by 14 December."
  Reminders are saved in `reminders.md`.
- **Answer questions**: "What are my deadlines this week?" (it checks the time
  and your files).

## Files in this folder

- `app.py` — the web server and chat page.
- `agent.py` — talks to Groq and runs the tools.
- `tools.py` — the tools: read notes, search files, draft email, reminders.
- `config.py` — settings, reads the API key from the environment.
- `templates/index.html` — the chat page.
- `requirements.txt` — the Python packages needed.
- `.env.example` — copy this to `.env` and add your key.
- `run.sh` — starts the app.
- `drafts/` — saved email drafts.
- `reminders.md` — saved reminders.

## Rules the agent follows

- It only reads and writes inside your workspace folder.
- It never sends an email, never pushes to GitHub, never pays for anything.
- It never invents facts, dates, or scores. If it does not know, it says so.
- Your API key stays in your own `.env` file and is never uploaded anywhere.

## If something goes wrong

- **"No Groq API key is set"**: your `.env` file is missing or the key is not
  pasted in it. Repeat Step 3 and restart the app.
- **"Groq request failed"**: check your internet connection and that the key is
  correct. The free Groq tier has a daily limit; if you hit it, wait and try
  again later.
- **Phone cannot open the page**: check both devices are on the same Wi-Fi, the
  app is still running on the laptop, and you used the laptop's current IP.
