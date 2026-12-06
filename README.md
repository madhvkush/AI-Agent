# Python AI Assistant Programs

This repository contains three small command-line programs that call a chat model through an OpenAI-compatible API.

## Requirements

- Python 3.8 or newer
- Access to an OpenAI-compatible API and a model available through that API

## Install and check Python on Windows

Check whether the Python launcher is installed:

```powershell
py --version
```

If it is not installed and you have Windows Package Manager (`winget`), install Python 3.12 with:

```powershell
winget install --exact --id Python.Python.3.12
```

<mark style="background-color: #fff2ac;">Alternatively, install Python from [python.org](https://www.python.org/downloads/windows/). After installation, open a new PowerShell window and run `py --version` again.</mark>

## Install Ollama on Windows

Install Ollama using the [official Windows installer](https://ollama.com/download/windows), then open a new PowerShell window and check that it is available:

```powershell
ollama --version
```

Download a model for local use (this example uses `llama3.2`):

```powershell
ollama pull llama3.2
ollama list
```

Keep Ollama running while using the Python programs. Its local OpenAI-compatible API is available at `http://localhost:11434/v1/`. If you choose a different model, use the exact model name shown by `ollama list` for the `MODEL` setting.

## Setup

Run these commands from the project directory in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

If the copy command does not work, create `.env` manually in the project root using VS Code:

1. In the Explorer, choose **New File** and name it `.env` (make sure it is not saved as `.env.txt`).
2. Add these settings, changing `MODEL` if you pulled a different Ollama model:

   ```dotenv
   BASE_URL=http://localhost:11434/v1/
   API_KEY=ollama
   MODEL=llama3.2
   ```

3. Save the file. If `.env` already exists, edit it instead of replacing it.

You do not need to upgrade pip to run these programs. They need the `openai` and `python-dotenv` packages. Check whether both are installed in the active environment:

```powershell
python -m pip show openai python-dotenv
```

If either package is missing, install both:

```powershell
python -m pip install openai python-dotenv
```

The `.env.example` template is configured for local Ollama. If you already have a `.env` file, keep it and confirm its settings instead of replacing it:

- `BASE_URL=http://localhost:11434/v1/`
- `API_KEY=ollama` (required by the OpenAI client; ignored by local Ollama)
- `MODEL=llama3.2` (or the exact model name you pulled)

Keep `.env` private. It is ignored by Git; do not commit credentials.

## Run a program

With the virtual environment activated and `.env` configured, run any script from the project directory:

```powershell
python .\1_hello.py
python .\2_assistant.py
python .\3_assistantWithMemory.py
```

- `1_hello.py` sends a sample prompt and prints the response.
- `2_assistant.py` runs a prompt-and-response loop. Enter `quit` to exit.
- `3_assistantWithMemory.py` runs a conversation loop and sends the conversation history with each prompt. Enter `quit` to exit.

To leave the virtual environment when finished:

```powershell
deactivate
```
