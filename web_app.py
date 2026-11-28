
from flask import Flask, render_template, request, jsonify, session
import urllib.request
import urllib.error
import json
import os
import re

app = Flask(__name__)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "smollm2-local-development-secret"
)

API_URL = "http://localhost:12434/engines/v1/chat/completions"
MODEL = "ai/smollm2"


def remember_facts(message, facts):
    """Store simple personal facts in the browser session."""

    text = message.strip()

    # Remember favorite/favourite color
    color_match = re.search(
        r"my favou?rite colou?r is ([a-zA-Z]+)",
        text,
        re.IGNORECASE
    )

    if color_match:
        facts["favorite_color"] = color_match.group(1).lower()

    # Remember user's name
    name_match = re.search(
        r"my name is ([a-zA-Z]+)",
        text,
        re.IGNORECASE
    )

    if name_match:
        facts["name"] = name_match.group(1)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    body = request.get_json(silent=True) or {}
    user_message = body.get("message", "").strip()

    if not user_message:
        return jsonify({
            "error": "Please enter a message."
        }), 400

    # Get conversation and saved facts from this browser session
    chat_history = session.get("chat_history", [])
    facts = session.get("facts", {})

    # Save facts from the user's message
    remember_facts(user_message, facts)

    # Add the user's message to history
    chat_history.append({
        "role": "user",
        "content": user_message
    })

    # Detect favorite-color questions
    question = user_message.lower()

    is_color_question = (
        "favorite color" in question
        or "favourite color" in question
        or "favorite colour" in question
        or "favourite colour" in question
    )

    # Answer directly from saved memory
    if is_color_question:
        favorite_color = facts.get("favorite_color")

        if favorite_color:
            answer = (
                f"Your favorite color is {favorite_color}."
            )

            chat_history.append({
                "role": "assistant",
                "content": answer
            })

            session["chat_history"] = chat_history[-20:]
            session["facts"] = facts
            session.modified = True

            return jsonify({
                "answer": answer
            })

    # Prepare saved facts for SmolLM2
    facts_text = json.dumps(facts)

    system_message = {
        "role": "system",
        "content": (
            "You are a helpful assistant. "
            "Use these saved user facts when answering: "
            + facts_text +
            ". These facts were explicitly provided by the user. "
            "Answer questions about them directly. "
            "Do not invent personal information."
        )
    }

    # Send conversation to Docker Model Runner
    data = {
        "model": MODEL,
        "messages": [system_message] + chat_history[-20:],
        "max_tokens": 300,
        "temperature": 0.2
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json"
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            req,
            timeout=120
        ) as response:
            result = json.loads(
                response.read().decode("utf-8")
            )

        answer = result["choices"][0]["message"]["content"]

        # Save AI response
        chat_history.append({
            "role": "assistant",
            "content": answer
        })

        # Save history and facts in the session
        session["chat_history"] = chat_history[-20:]
        session["facts"] = facts
        session.modified = True

        return jsonify({
            "answer": answer
        })

    except urllib.error.URLError as error:
        app.logger.error("Model connection error: %s", error)

        return jsonify({
            "error": (
                "Could not connect to Docker Model Runner. "
                "Check that Docker Desktop and the model are running."
            )
        }), 500

    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        app.logger.error("Invalid model response: %s", error)

        return jsonify({
            "error": "The model returned an unexpected response."
        }), 500


@app.route("/clear", methods=["POST"])
def clear_chat():
    # Clear conversation and saved facts
    session.pop("chat_history", None)
    session.pop("facts", None)
    session.modified = True

    return jsonify({
        "message": "Chat and memory cleared."
    })


if __name__ == "__main__":
    app.run(debug=True)
