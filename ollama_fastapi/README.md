# Ollama FastAPI

A small FastAPI application that sends chat messages to a local LLM running through [Ollama](https://ollama.com/).

The API uses the Ollama Python client and connects to Ollama at `http://localhost:11434`. The default chat model is `gemma:2b`.

## Features

- FastAPI server with automatic interactive API documentation
- Local Ollama LLM inference
- Chat endpoint that accepts a text message
- No API key or external AI service required

## Requirements

- Windows with PowerShell
- Python 3.10 or newer
- Ollama installed

Install the Python dependencies from the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install fastapi "uvicorn[standard]" ollama
```

If you use the repository requirements file:

```powershell
pip install -r requirements.txt
```

## Start Ollama

Start the Ollama service:

```powershell
ollama serve
```

Keep this terminal running while using the API.

Ollama normally listens on `http://localhost:11434`.

## Local Models

Download and run a model:

```powershell
ollama run gemma:2b
```

You can also use Qwen 3:

```powershell
ollama run qwen3:4b
```

> The model name `quen3:4b` in the original instructions was likely a typo. The correct Ollama model name is usually `qwen3:4b`.

View running or downloaded models:

```powershell
ollama list
ollama ps
```

## Stop Ollama and Models

Stop a running local model:

```powershell
ollama stop gemma:2b
```

Stop Ollama completely on Windows:

```powershell
Get-Process ollama* | Stop-Process -Force
```

## Run the FastAPI Server

From the repository root:

```powershell
uvicorn ollama_fastapi.server:app --reload --host 127.0.0.1 --port 8000
```

Or run it from inside this folder:

```powershell
cd ollama_fastapi
uvicorn server:app --reload --host 127.0.0.1 --port 8000
```

## API Endpoints

### Health Check

```text
GET /
```

Example response:

```json
{
  "Hello": "World"
}
```

Example command:

```powershell
curl http://127.0.0.1:8000/
```

### Chat

```text
POST /chat
```

The request body must be a JSON string containing the user's message.

PowerShell example:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/chat" `
  -H "Content-Type: application/json" `
  -d '"Hello! What can you help me with?"'
```

Example response:

```json
{
  "response": "I can help answer questions, explain concepts, and assist with writing."
}
```

The chat endpoint currently uses `gemma:2b`. To use another installed model, change this value in `server.py`:

```python
model="gemma:2b"
```

For example:

```python
model="qwen3:4b"
```

## Interactive API Documentation

With the FastAPI server running, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

The Swagger UI can be used to test the `/chat` endpoint directly.

## Project Structure

```text
ollama_fastapi/
|-- README.md
`-- server.py
```

## Troubleshooting

### Ollama connection refused

Make sure Ollama is running:

```powershell
ollama serve
```

Then confirm the Ollama API is reachable:

```powershell
curl http://localhost:11434/api/tags
```

### Model not found

Download the model before starting the FastAPI request:

```powershell
ollama run gemma:2b
```

Use the exact model name configured in `server.py`.