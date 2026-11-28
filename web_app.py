
from flask import Flask, render_template, request, jsonify
import urllib.request
import urllib.error
import json

app = Flask(__name__)

API_URL = "http://localhost:12434/engines/v1/chat/completions"
MODEL = "ai/smollm2"

# Stores conversation messages for each browser session
chat_history = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Please enter a message"}), 400

    # Add the new user message to conversation history
    chat_history.append({
        "role": "user",
        "content": user_message
    })

    data = {
        "model": MODEL,
        "messages": chat_history,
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

        # Save the AI response for future messages
        chat_history.append({
            "role": "assistant",
            "content": answer
        })

        return jsonify({"answer": answer})

    except urllib.error.URLError:
        # Remove the unanswered user message
        chat_history.pop()

        return jsonify({
            "error": "Could not connect to Docker Model Runner. "
                     "Check that Docker Desktop is running."
        }), 500


@app.route("/clear", methods=["POST"])
def clear_chat():
    chat_history.clear()
    return jsonify({"message": "Conversation cleared"})


if __name__ == "__main__":
    app.run(debug=True)
