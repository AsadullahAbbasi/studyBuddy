# 📚 StudyLens AI — Smart Notes & PYQ Analyzer

StudyLens AI is a beginner-friendly, AI-powered study assistant that helps students turn dense lecture PDFs, syllabus notes, and previous year question (PYQ) papers into structured summaries, intuitive real-world analogies, custom practice quizzes, and interactive Q&A.

---

## 🎯 Problem & Solution

**The Problem:** Students often struggle with lengthy, unstructured PDFs, textbook chapters, and past exam papers—spending hours passively rereading instead of actively understanding concepts and testing themselves.

**The Solution:** StudyLens AI lets students upload any text-based PDF or paste raw notes and immediately generate:
1. **Smart Summary & Real-World Analogies:** Breaks down complex technical topics into core concepts, intuitive analogies, and high-yield exam takeaways tailored to difficulty level.
2. **Practice Quiz Generator:** Creates conceptual multiple-choice questions (with an answer key and explanations separated at the bottom) for active recall.
3. **Ask Your Notes (Document Q&A):** Answers specific doubts grounded directly in the uploaded study material.

---

## 🛠️ Tech Stack & AI Implementation

* **Frontend & Web Framework:** [Streamlit](https://streamlit.io/) (Python)
* **AI Inference & SDK:** [Groq](https://groq.com/) (`groq` Python SDK) with dynamic active open-source LLM selection (e.g., Llama / Qwen models)
* **PDF Text Extraction:** `pypdf`
* **Deployment:** Render Web Service
* **Environment Management:** `python-dotenv`

### How AI Contributes
Instead of passing raw prompts directly to an LLM, StudyLens AI uses structured **system instructions** and adjustable difficulty parameters to enforce consistent study formatting, separate quiz questions from answer keys, and ground Q&A responses in the user's uploaded document. It also dynamically queries active chat models on Groq so the app stays resilient to model deprecations.

---

## 🚀 How to Run Locally

### 1. Clone the Repository
```bash
git clone [https://github.com/Divyanshu30P/studylens.git](https://github.com/Divyanshu30P/studylens.git)
cd studylens