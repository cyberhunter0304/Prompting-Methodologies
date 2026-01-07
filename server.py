from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from openai import OpenAI
import os
import re

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)


def get_api_key():
    key = os.environ.get("OPENAI_API_KEY")
    if key:
        return key
    # Fallback: try to read from existing Task 1.py (if present)
    try:
        this_dir = os.path.dirname(__file__)
        t1_path = os.path.join(this_dir, "Task 1.py")
        with open(t1_path, "r", encoding="utf-8") as f:
            txt = f.read()
        m = re.search(r"api_key\s*=\s*[\"'](.+?)[\"']", txt)
        if m:
            return m.group(1)
    except Exception:
        pass
    raise RuntimeError("OPENAI_API_KEY not set and not found in Task 1.py")


API_KEY = get_api_key()
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=API_KEY)


@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    prompt = data.get("prompt", "")

    # Load kb
    kb_path = os.path.join(os.path.dirname(__file__), "kb.txt")
    kb_text = ""
    if os.path.exists(kb_path):
        with open(kb_path, "r", encoding="utf-8") as f:
            kb_text = f.read().strip()

    messages = [
        {
            "role": "system",
            "content": [
                {"type": "text", "text": "Knowledge base:\n" + kb_text}
            ],
        },
        {
            "role": "user",
            "content": [{"type": "text", "text": prompt}],
        },
    ]

    completion = client.chat.completions.create(
        extra_body={}, model="openai/gpt-4o-mini", messages=messages
    )

    # Extract useful text from response
    try:
        resp_content = completion.choices[0].message.content
    except Exception:
        resp_content = str(completion)

    if isinstance(resp_content, list):
        # find first text entry
        text = None
        for part in resp_content:
            if isinstance(part, dict) and "text" in part:
                text = part["text"]
                break
        if text is None:
            text = str(resp_content)
    else:
        text = str(resp_content)

    return jsonify({"response": text})


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860, debug=True)
