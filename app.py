# Web server for Malahil's personal AI agent.
# Run: python app.py, then open http://localhost:5000 on this laptop,
# or http://<laptop-IP>:5000 on your phone (same Wi-Fi).

import os

from dotenv import load_dotenv

load_dotenv()

from flask import Flask, jsonify, render_template, request

import config
from agent import Agent

app = Flask(__name__)
agent = Agent()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/status")
def status():
    return jsonify({"key_configured": agent.ready, "model": config.MODEL})


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Write a message first."}), 400
    history = data.get("history") or []
    try:
        reply = agent.chat(message, history=history)
    except Exception as exc:  # keep the server up and show a plain error
        return jsonify({"error": f"Groq request failed: {exc}"}), 502
    return jsonify({"reply": reply})


if __name__ == "__main__":
    print(f"Open http://localhost:{config.PORT} on this laptop.")
    print("On your phone (same Wi-Fi), open http://<your-laptop-IP>:" f"{config.PORT}")
    if not agent.ready:
        print("Note: GROQ_API_KEY is not set. The chat will tell you how to add it.")
    app.run(host=config.HOST, port=config.PORT)
