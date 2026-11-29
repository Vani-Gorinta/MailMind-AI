# AI Email Assistant Agent

## Overview
A Streamlit application that uses a locally running Ollama LLM to generate email drafts, suggest replies, and categorize messages.

## Technology
Python, Streamlit, Ollama + Llama 3.2, LangChain, SQLite, Git/GitHub.

## Setup (Windows PowerShell)
1. Install Python 3.10+ and Ollama.
2. Download the model once: `ollama pull llama3.2`
3. Open PowerShell in this folder and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

Ollama normally runs as a background app on Windows. If it is not running, open another terminal and run `ollama serve`.

## Features
- Manual action selection or AI task routing
- Generate a new email with subject and body
- Suggest a reply to pasted incoming email
- Categorize messages as Work, Personal, or Urgent with a reason
- Edit subject/body and save the edited version
- SQLite draft history persists across restarts
- Input validation and helpful model/response errors

## Limitations
- Drafts are not sent automatically.
- Output quality depends on the local model and the details supplied.
- Review all generated content before using it.

## GitHub submission
Initialize a Git repository in this folder, commit the source files, and push it to your GitHub repository. Do not commit `.venv/`, `.env`, or `drafts.db`.
