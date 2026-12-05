# 📚 StudyLens AI — Smart Notes & PYQ Analyzer

> **Built for: Build Your First AI App 2026 Hackathon (Hosted by Yasir Insights)**

StudyLens AI is a beginner-friendly, AI-powered study assistant that helps students turn dense lecture PDFs, syllabus notes, and previous year question (PYQ) papers into structured summaries, intuitive real-world analogies, custom practice quizzes, and interactive Q&A.

---

## 🎯 Problem & Solution

**The Problem:** Students often struggle with lengthy, unstructured PDFs, textbook chapters, and past exam papers—spending hours passively rereading instead of actively understanding concepts and testing themselves.

**The Solution:** StudyLens AI lets students upload any text-based PDF or paste raw notes and immediately generate:
1. **Smart Summary & Real-World Analogies:** Breaks down complex technical topics into core concepts, intuitive analogies, and high-yield exam takeaways tailored to difficulty level.
2. **Practice Quiz Generator:** Creates conceptual multiple-choice questions (with a hidden answer key & explanations at the bottom) for active recall.
3. **Ask Your Notes (Document Q&A):** Answers specific doubts grounded directly in the uploaded study material.

---

## 🛠️ Tech Stack & AI Implementation

* **Frontend & Web Framework:** [Streamlit](https://streamlit.io/) (Python)
* **AI Model & SDK:** Google Gemini (`gemini-2.5-flash`) via the official `google-genai` Python SDK
* **PDF Text Extraction:** `pypdf`
* **Environment Management:** `python-dotenv`

### How AI Contributes
Instead of passing raw prompts directly to an LLM, StudyLens AI uses structured **system instructions** and adjustable difficulty parameters to enforce consistent study formatting, separate quiz questions from answer keys, and ground Q&A responses in the user's uploaded document.

---

## 🚀 How to Run Locally

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/studylens-ai.git
cd studylens-ai
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up Your Free API Key
1. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/).
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Open `.env` and replace `your_gemini_api_key_here` with your actual key. *(Alternatively, you can paste your key directly into the app's sidebar when running it.)*

### 4. Launch the App
```bash
streamlit run app.py
```

---

## ☁️ Free Cloud Deployment (Streamlit Community Cloud)

1. Push this repository to a public GitHub repo.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and click **New app**.
3. Select your repository, branch (`main`), and main file path (`app.py`).
4. Click **Advanced settings -> Secrets** and add:
   ```toml
   GEMINI_API_KEY = "your_actual_gemini_api_key"
   ```
5. Click **Deploy**!

---

## 💡 My Contribution & What I Learned

* **What I Built:** Designed the user workflow, built the PDF extraction pipeline (`pypdf`), engineered structured system prompts for three distinct study modes, implemented safe API key handling (supporting both server secrets and Bring-Your-Own-Key fallback), and added Markdown export buttons.
* **What I Learned:** How to integrate the `google-genai` SDK with Streamlit, handle token/character limits on free-tier APIs, keep API keys secure using `.gitignore` and environment variables, and structure LLM prompts for reliable educational output.
* **AI-Assisted Tools Used:** Used AI coding assistance for initial boilerplate scaffolding, CSS styling refinements, and documentation structure.

---

## 📜 Credits & Acknowledgements
* Powered by **Google Gemini API** (`google-genai`).
* Built with **Streamlit** and **pypdf**.
