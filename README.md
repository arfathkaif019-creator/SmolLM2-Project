
# SmolLM2 AI Chatbot

A local AI chatbot powered by the SmolLM2 language model using Docker Model Runner and Python.

## Model

- Model: SmolLM2
- Model ID: ai/smollm2
- Runtime: Docker Model Runner
- Language: Python

## Requirements

- Python 3
- Docker Desktop
- Docker Model Runner

## Setup

Pull the model:

```powershell
docker model pull ai/smollm2
```

Enable the API:

```powershell
docker desktop enable model-runner --tcp 12434
```

## Run

```powershell
python app.py
```

Ask questions in the terminal and receive AI-generated responses.

Type `exit` to stop the chatbot.
