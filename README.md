# StudyBuddy

**Understand better. Study smarter.**

StudyBuddy is a Streamlit study assistant that turns lecture PDFs and notes into clear summaries, interactive quizzes, flashcards, exam practice questions, and grounded Q&A — powered by Groq.

This project builds on the original open-source [StudyLens](https://github.com/Divyanshu30P/studylens) application.

---

## Features

- **Multiple PDF upload** or direct text input, with combined document previews and safe truncation
- **Smart summaries** with real-world analogies and adjustable explanation depth
- **Interactive practice quizzes** with scoring, answer review, and short explanations
- **Flashcards** with reveal/hide answers and previous/next navigation
- **Important exam questions** (short, long, and conceptual) with optional suggested answers
- **Ask Your Notes** document Q&A grounded in uploaded material
- **English / Roman Urdu** AI response language setting
- **Downloadable study guides** as Markdown and PDF
- **Session persistence** so generated results do not disappear on Streamlit reruns
- **Dynamic Groq model selection** using the original StudyLens approach

---

## Tech Stack

- **App framework:** [Streamlit](https://streamlit.io/)
- **AI:** [Groq](https://groq.com/) Python SDK
- **PDF text extraction:** `pypdf`
- **PDF export:** `reportlab`
- **Environment variables:** `python-dotenv`

---

## Run Locally

### 1. Install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure your Groq API key

Copy `.env.example` to `.env` and add your key from [Groq Console](https://console.groq.com/):

```env
GROQ_API_KEY=
```

If no server key is configured, you can still paste a key in the app **Settings** panel.

### 3. Start StudyBuddy

```bash
streamlit run app.py
```

---

## Deploy on Render

This repository includes a `render.yaml` Blueprint for one-click setup, or you can configure a **Web Service** manually:

1. Push this repo to GitHub (`.env` is gitignored and will not be uploaded).
2. In Render, create a **Blueprint** (or **New → Web Service**) from your repository:

   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `streamlit run app.py --server.address=0.0.0.0 --server.port=$PORT --server.headless=true`
   - **Health check path:** `/_stcore/health`

3. Add the environment variable in Render **Environment**:

   - `GROQ_API_KEY` = your Groq API key

When a server key is configured, students can use the app without entering their own key.

---

## Streamlit Community Cloud

Add this secret in **App Settings → Secrets** (see `.streamlit/secrets.toml.example`):

```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

---

## Notes

- Study material is treated as reference data, not system instructions.
- Exam questions are suggested practice prompts based on your material, not guaranteed exam predictions.
- Roman Urdu responses use English letters and keep important technical terms in English.
- Never commit a real `.env` file or API key to GitHub.

---

## Attribution

Original project: [Divyanshu30P/studylens](https://github.com/Divyanshu30P/studylens)
