# 🤖 MailMind AI – AI Email Assistant Agent

## 📌 Overview

MailMind AI is an AI-powered email assistant built using Python and Streamlit. It uses a locally running Ollama Large Language Model (LLM) to help users write professional emails, generate suitable replies, and categorize email messages.

The application provides a simple, interactive workspace where users can generate, edit, save, and download email drafts without using paid AI APIs.

## ✨ Features

- **Generate Email:** Create professional email drafts based on user instructions.
- **Suggest Reply:** Generate appropriate replies to incoming emails.
- **Email Categorization:** Classify emails into Work, Personal, or Urgent categories.
- **Auto-detect Task:** Automatically identify the user's email-related task.
- **Editable Drafts:** Edit generated email subjects and body content.
- **Save Drafts:** Store email drafts using SQLite database.
- **Draft History:** View and manage previously saved drafts.
- **Download Email:** Download generated emails for future use.
- **Local AI Processing:** Generate responses using Ollama without requiring a paid API key.
- **Dark Dashboard:** User-friendly interface with a modern dark theme.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Large Language Model:** Ollama – Llama 3.2 1B
- **AI Framework:** LangChain
- **Database:** SQLite
- **Version Control:** Git and GitHub

## 📸 Application Screenshots

### 1. Dashboard
![MailMind AI Dashboard](Screenshots/dashboard.png)

### 2. Email Assistant
![Email Assistant](Screenshots/email_assistant.png)

### 3. AI Generated Email
![AI Generated Email](Screenshots/ai_generated_email.png)

### 4. Saved Drafts
![Saved Drafts](Screenshots/saved_drafts.png)

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above
- Ollama
- Git (optional)

### Step 1: Install Ollama

Download and install Ollama from:

https://ollama.com/download

### Step 2: Download the AI Model

Open Windows PowerShell and run:

```powershell
ollama pull llama3.2:1b
```

### Step 3: Clone the Repository

```powershell
git clone https://github.com/Vani-Gorinta/MailMind-AI.git
```

Navigate to the project folder:

```powershell
cd MailMind-AI
```

### Step 4: Create a Virtual Environment

```powershell
py -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```powershell
python -m streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

http://localhost:8501

**Note:** Ollama should be running in the background while using the application.

## 🗂️ Project Structure

```text
AI Email Assistant Agent/
│
├── app.py
├── agent.py
├── email_tools.py
├── prompts.py
├── database.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── Screenshots/
│   ├── dashboard.png
│   ├── email_assistant.png
│   ├── ai_generated_email.png
│   └── saved_drafts.png
│
├── tests/
│   ├── test_database.py
│   └── test_email_tools.py
│
└── submission/
    └── TEST_CASES.md
```

## 🔒 Limitations

- Generated emails are saved as drafts and are not automatically sent.
- Response speed depends on the computer's hardware and the local AI model.
- Output quality depends on the selected model and the information provided.
- Users should review generated emails before using them.

## 🚀 Future Enhancements

- Gmail integration for managing emails.
- Email attachment support.
- Improved AI response accuracy.
- Advanced email search and filtering.
- Support for additional local language models.

## 👩‍💻 Author

**Vani Gorinta**

GitHub: [Vani-Gorinta](https://github.com/Vani-Gorinta)

Project Repository: [MailMind AI](https://github.com/Vani-Gorinta/MailMind-AI)

---

*MailMind AI – Making Email Communication Smarter and Easier.*git status