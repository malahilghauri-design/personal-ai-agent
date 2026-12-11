# Malahil's personal AI agent. Talks to the free Groq API and can use local tools.
# No API key is stored here. The key comes from the GROQ_API_KEY environment variable.

import json

import config
import tools

SYSTEM_PROMPT = (
    "You are Malahil Ghauri's personal AI assistant. Malahil is a BS Artificial "
    "Intelligence student at The Islamia University of Bahawalpur, Pakistan, in her "
    "5th semester. She is applying for fully funded scholarships, fellowships and a "
    "semester exchange, and she builds AI projects on GitHub. "
    "Answer in simple English or Roman Urdu, matching how she writes. Keep answers "
    "short and direct. Use the tools when she asks about her notes, files, reminders "
    "or drafts. Never send an email, never pay for anything, and never invent facts, "
    "dates or scores. If you do not know something, say so plainly."
)

MAX_TOOL_ROUNDS = 5


class Agent:
    def __init__(self, api_key=None, model=None):
        self.api_key = api_key if api_key is not None else config.GROQ_API_KEY
        self.model = model or config.MODEL
        self.client = None
        if self.api_key:
            from groq import Groq

            self.client = Groq(api_key=self.api_key)

    @property
    def ready(self):
        return self.client is not None

    def chat(self, user_message, history=None):
        """One chat turn. history is a list of {"role": ..., "content": ...}."""
        if not self.ready:
            return (
                "No Groq API key is set. Add your free key to the .env file "
                "(see README.md step 1), then restart the app."
            )
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for item in history or []:
            if item.get("role") in ("user", "assistant") and item.get("content"):
                messages.append({"role": item["role"], "content": item["content"]})
        messages.append({"role": "user", "content": user_message})

        for _ in range(MAX_TOOL_ROUNDS):
            reply = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                tools=tools.TOOLS,
                tool_choice="auto",
                temperature=0.5,
                max_tokens=1500,
            )
            choice = reply.choices[0].message
            if not choice.tool_calls:
                return choice.content or "I have no answer for that."
            messages.append(choice)
            for call in choice.tool_calls:
                func = tools.FUNCTIONS.get(call.function.name)
                try:
                    args = json.loads(call.function.arguments or "{}")
                except json.JSONDecodeError:
                    args = {}
                result = func(**args) if func else "Unknown tool."
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": call.id,
                        "content": str(result),
                    }
                )
        return "That took too many steps. Please ask it in a smaller way."
