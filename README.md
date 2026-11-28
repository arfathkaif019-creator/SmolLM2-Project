# SmolLM2 AI Chatbot

A local AI chatbot powered by **SmolLM2**, Docker Model Runner, and Flask.

## Features

- Chat with SmolLM2 using a web interface
- Local model inference through Docker Model Runner
- Flask backend with Python
- Conversation history stored in browser sessions
- Simple memory for user facts, such as favorite color
- Clear Chat button to reset conversation and memory
- Responsive dark-themed interface

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Docker Model Runner
- SmolLM2

## How to Run

1. Install Docker Desktop and enable Docker Model Runner.
2. Make sure the SmolLM2 model is available.
3. Install Flask:

   ```bash
   python -m pip install flask
   ```

4. Start the chatbot:

   ```bash
   python web_app.py
   ```

5. Open your browser at:

   http://127.0.0.1:5000

## Project Structure

```text
SmolLM2-Project/
├── app.py
├── web_app.py
├── README.md
└── templates/
    └── index.html
```

## Note

This project runs the language model locally through Docker Model Runner. The chatbot's simple personal-fact memory is stored in the Flask browser session.
