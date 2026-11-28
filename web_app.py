
from flask import Flask, render_template, request, jsonify
import urllib.request
import urllib.error
import json

app = Flask(__name__)

API_URL = "http://localhost:12434/engines/v1/chat/completions"
MODEL = "ai/smollm2"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Please enter a message"}), 400

    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": user_message
            }
        ],
        "max_tokens": 300,
        "temperature": 0.7
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["choices"][0]["message"]["content"]

        return jsonify({"answer": answer})

    except urllib.error.URLError as error:
        return jsonify({
            "error": "Could not connect to Docker Model Runner. "
                     "Check that Docker Desktop is running."
        }), 500


if __name__ == "__main__":
    app.run(debug=True)
