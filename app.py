import json
import urllib.request
import urllib.error

API_URL = "http://localhost:12434/engines/v1/chat/completions"
MODEL = "ai/smollm2"

print("================================")
print("       SmolLM2 AI Chatbot")
print("================================")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ],
        "max_tokens": 300,
        "temperature": 0.7
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["choices"][0]["message"]["content"]
        print("\nSmolLM2:", answer, "\n")

    except urllib.error.URLError as error:
        print("\nCould not connect to Docker Model Runner.")
        print("Check that Docker Desktop is running and TCP is enabled.")
        print("Details:", error, "\n")
        