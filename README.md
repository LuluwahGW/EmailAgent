# Email Agent

An AI agent that reads my Gmail inbox on a schedule, sorts emails by importance, and summarizes what needs my attention.

> **Status:** Step 1 of 4 is done. It reads Gmail and an LLM flags urgent emails. The agent loop, scheduling and summaries are in progress (see [Roadmap](#roadmap)).

## Goal

Every day, the agent should:
1. **Read** new emails from Gmail (read-only).
2. **Organize** them by importance: urgent / important / low priority.
3. **Summarize** what needs action, so I don't have to read every email.

## How it works (current version)

```mermaid
flowchart LR
    A[Gmail API<br/>read-only] -->|email dicts| B[main.py]
    B -->|one email| C[classifier.py]
    C -->|prompt| D[LLM on Groq<br/>gpt-oss-120b]
    D -->|JSON: urgent + reason| C
    C --> B
    B --> E[Report in terminal]
```

- `gmail_client.py` logs in with OAuth and fetches recent emails (sender, subject, snippet).
- `classifier.py` sends each email to an LLM with a system prompt that defines "urgent" and gets back **structured JSON**: `{"urgent": true, "reason": "..."}`.
- `main.py` connects the two and prints a report.

## Tech stack

- Python 3
- Gmail API + Google OAuth 2.0 (`gmail.readonly` scope)
- Groq API (LLM: `openai/gpt-oss-120b`)
- `python-dotenv` for secrets

## Setup

1. Clone and install:
   ```bash
   git clone https://github.com/LuluwahGW/email-agent.git
   cd email-agent
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Create a `.env` file:
   ```
   GROQ_API_KEY=your-groq-key
   ```
3. Gmail access:
   - In Google Cloud Console: enable the **Gmail API**, set up the OAuth consent screen, and add your Gmail as a **test user**.
   - Create an **OAuth client ID (Desktop app)**, download it, and save it as `credentials.json` in the project folder.

## Usage

```bash
python3 main.py
```
The first run opens a browser to log in to Google, and then saves a `token.json` so you only log in once.

Example output:
```
Email from hr@company.com classified as urgent: True. Reason: Needs response before Thursday
Email from deals@shop.com classified as urgent: False. Reason: Promotional sale email
```

## Project structure

```
email-agent/
├── main.py              # runs the pipeline
├── classifier.py        # LLM call -> {"urgent", "reason"}
├── gmail_client.py      # OAuth login + fetch emails
├── sample_emails.json   # fake emails for testing without Gmail
├── requirements.txt
└── .gitignore           # keeps .env, credentials.json, token.json out of git
```

## Design decisions

- **Read-only Gmail scope:** the agent can never send, delete or change emails.
- **Structured JSON output** (`response_format`): the code gets a reliable dict instead of free text.
- **`temperature=0`:** the same email gives the same answer, which makes testing repeatable.
- **Secrets stay local:** API keys and OAuth tokens are in `.env` / `token.json` and ignored by git.

## Roadmap

- [x] **Step 1: Pipeline.** Gmail → LLM → urgent / not urgent with a reason.
- [ ] **Step 2: Agent.** LangGraph agent with tools (fetch, classify, summarize) that decides which steps to run.
- [ ] **Organize by importance:** urgent / important / low priority.
- [ ] **Daily summary:** a short digest of what needs action.
- [ ] **Scheduling:** run automatically every day.
- [ ] **Step 3: RAG.** Embed past emails in a vector database (Chroma) so the agent can answer "what did X say about Y?".
- [ ] **Step 4: Evaluation.** Test on labeled sample emails and measure accuracy and speed.