import os
import streamlit as st
from pypdf import PdfReader
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="StudyLens AI — Smart Notes & PYQ Analyzer",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom minimal CSS for clean UI
st.markdown(
    """
    <style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
    }
    .sub-header {
        font-size: 1.05rem;
        color: #6b7280;
        margin-bottom: 1.5rem;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def extract_text_from_pdf(uploaded_file) -> str:
    """Extracts text from an uploaded PDF file safely."""
    reader = PdfReader(uploaded_file)
    pages_text = []
    for idx, page in enumerate(reader.pages):
        text = page.extract_text()
        if text and text.strip():
            pages_text.append(f"--- Page {idx + 1} ---\n{text.strip()}")
    return "\n\n".join(pages_text)


def get_ai_client(user_api_key: str):
    """Initializes the Groq client using user key or environment secret."""
    api_key = user_api_key.strip() if user_api_key else os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        return None
    return Groq(api_key=api_key)


def get_available_model(client) -> str:
    """Automatically selects an active text/chat model from the user's Groq account."""
    models = client.models.list().data
    excluded = ("whisper", "guard", "tts", "playai", "distil-whisper", "safeguard")
    chat_models = [
        m.id for m in models
        if not any(tag in m.id.lower() for tag in excluded)
    ]
    preferred_keywords = ("llama", "qwen", "gemma", "mixtral", "deepseek")
    for kw in preferred_keywords:
        for mid in chat_models:
            if kw in mid.lower():
                return mid
    return chat_models[0] if chat_models else "llama-3.1-8b-instant"


def generate_ai_response(client, system_instruction: str, user_prompt: str) -> str:
    """Calls an active Groq chat model with structured system instructions."""
    active_model = get_available_model(client)
    response = client.chat.completions.create(
        model=active_model,
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content


# --- Sidebar Configuration ---
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown(
        "This app uses **Groq AI** (auto-selecting an active open LLM) to turn raw study notes or exam papers into structured study guides."
    )

    host_key_available = bool(os.getenv("GROQ_API_KEY", "").strip())

    if host_key_available:
        st.success("✅ Host API Key is active!")
        user_api_key = st.text_input(
            "Optional: Use your own Groq API Key",
            type="password",
            placeholder="gsk_...",
            help="Leave blank to use the built-in free demo key, or paste your own key from console.groq.com.",
        )
    else:
        st.warning("⚠️ No server API key detected.")
        user_api_key = st.text_input(
            "Enter your Groq API Key *",
            type="password",
            placeholder="gsk_...",
            help="Get a free API key at https://console.groq.com/",
        )

    st.divider()
    st.subheader("📖 How to Use")
    st.markdown(
        """
        1. **Upload a PDF** (lecture notes, syllabus, or past exam paper) **or paste text**.
        2. Choose a study tool tab:
           - **Concept Summary & Analogy**
           - **Exam Quiz Generator**
           - **Ask Your Notes (Q&A)**
        3. Click generate and revise smarter!
        """
    )
    st.divider()
    st.caption("Built for **Build Your First AI App 2026** Hackathon.")


# --- Main Header ---
st.markdown('<div class="main-header">📚 StudyLens AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-header">Turn dense lecture PDFs, syllabus notes, and past exam papers into clear summaries, intuitive analogies, and practice quizzes.</div>',
    unsafe_allow_html=True,
)

# --- Input Section ---
col1, col2 = st.columns([1, 1])

with col1:
    uploaded_pdf = st.file_uploader(
        "Upload Study Material (PDF)",
        type=["pdf"],
        help="Upload lecture slides, textbook chapters, or previous year question papers.",
    )

with col2:
    pasted_text = st.text_area(
        "Or Paste Notes / Topic Text Directly",
        height=135,
        placeholder="Paste a difficult paragraph, theorem, or syllabus topics here...",
    )

# Process Input
source_text = ""
if uploaded_pdf is not None:
    try:
        with st.spinner("Reading PDF pages..."):
            source_text = extract_text_from_pdf(uploaded_pdf)
        if not source_text:
            st.error("Could not extract readable text from this PDF. It might be a scanned image PDF.")
    except Exception as e:
        st.error(f"Error reading PDF: {e}")
elif pasted_text.strip():
    source_text = pasted_text.strip()

# Trim extremely long inputs to stay well within free-tier token limits
MAX_CHARS = 18000
if len(source_text) > MAX_CHARS:
    st.info(f"ℹ️ Input trimmed to the first {MAX_CHARS:,} characters to ensure fast free-tier processing.")
    source_text = source_text[:MAX_CHARS]

if source_text:
    with st.expander("👀 Preview Extracted Study Content", expanded=False):
        st.text(source_text[:2500] + ("\n... [truncated preview]" if len(source_text) > 2500 else ""))

st.divider()

# --- Feature Tabs ---
tab1, tab2, tab3 = st.tabs(
    ["🧠 Smart Summary & Analogies", "📝 Practice Quiz Generator", "💬 Ask Your Notes (Q&A)"]
)

# TAB 1: Summary & Analogies
with tab1:
    st.subheader("Understand Difficult Concepts Fast")
    difficulty = st.select_slider(
        "Explanation Depth",
        options=["Beginner (Simple Analogies)", "Standard Exam Prep", "Deep Technical Review"],
        value="Beginner (Simple Analogies)",
    )

    if st.button("✨ Generate Study Guide", type="primary", key="btn_summary"):
        client = get_ai_client(user_api_key)
        if not client:
            st.error("Please provide a Groq API key in the sidebar or set GROQ_API_KEY in Render Environment Variables.")
        elif not source_text:
            st.warning("Please upload a PDF or paste some text first!")
        else:
            system_prompt = (
                "You are an expert, encouraging university tutor. Your job is to transform raw study notes "
                "or exam papers into a clear, structured, easy-to-revise guide. "
                "Always organize your response with these exact Markdown sections:\n"
                "### 1. Core Overview\n"
                "### 2. Key Concepts & Definitions\n"
                "### 3. Real-World Analogy (Make complex ideas intuitive)\n"
                "### 4. High-Yield Exam Takeaways (Bullet points)"
            )
            user_prompt = f"Target Level: {difficulty}\n\nStudy Material:\n{source_text}"

            with st.spinner("Analyzing material and crafting your study guide..."):
                try:
                    output = generate_ai_response(client, system_prompt, user_prompt)
                    st.markdown(output)
                    st.download_button(
                        label="⬇️ Download Study Guide (.md)",
                        data=output,
                        file_name="studylens_guide.md",
                        mime="text/markdown",
                    )
                except Exception as e:
                    st.error(f"AI Generation failed: {e}")

# TAB 2: Quiz Generator
with tab2:
    st.subheader("Test Yourself Before the Exam")
    num_questions = st.slider("Number of Multiple-Choice Questions", min_value=3, max_value=10, value=5)

    if st.button("🎯 Generate Practice Quiz", type="primary", key="btn_quiz"):
        client = get_ai_client(user_api_key)
        if not client:
            st.error("Please provide a Groq API key in the sidebar or set GROQ_API_KEY in Render Environment Variables.")
        elif not source_text:
            st.warning("Please upload a PDF or paste some text first!")
        else:
            system_prompt = (
                "You are an exam creator. Generate high-quality conceptual multiple-choice questions strictly based on "
                "the provided study material. Do NOT reveal the answers immediately next to the questions. "
                "Format the output cleanly in Markdown:\n"
                "1. List all questions with options A, B, C, and D.\n"
                "2. At the very bottom under a horizontal rule (`---`), provide an **Answer Key & Brief Explanations** section."
            )
            user_prompt = f"Generate {num_questions} MCQs from this material:\n\n{source_text}"

            with st.spinner("Creating custom practice questions..."):
                try:
                    quiz_output = generate_ai_response(client, system_prompt, user_prompt)
                    st.markdown(quiz_output)
                    st.download_button(
                        label="⬇️ Download Quiz (.md)",
                        data=quiz_output,
                        file_name="studylens_quiz.md",
                        mime="text/markdown",
                    )
                except Exception as e:
                    st.error(f"Quiz generation failed: {e}")

# TAB 3: Document Q&A
with tab3:
    st.subheader("Ask Specific Questions About Your Material")
    user_question = st.text_input(
        "What do you want to clarify?",
        placeholder="e.g., What are the main differences between X and Y mentioned in these notes?",
    )

    if st.button("🔍 Get Answer", type="primary", key="btn_qa"):
        client = get_ai_client(user_api_key)
        if not client:
            st.error("Please provide a Groq API key in the sidebar or set GROQ_API_KEY in Render Environment Variables.")
        elif not source_text:
            st.warning("Please upload a PDF or paste some text first!")
        elif not user_question.strip():
            st.warning("Please type a question first!")
        else:
            system_prompt = (
                "You are a helpful study assistant. Answer the student's question accurately using the provided study material. "
                "If the material doesn't explicitly cover part of the question, clearly state what comes from the notes versus "
                "general background knowledge. Keep explanations clear, concise, and step-by-step."
            )
            user_prompt = f"Study Material:\n{source_text}\n\nStudent Question: {user_question}"

            with st.spinner("Searching your notes and formulating an answer..."):
                try:
                    answer = generate_ai_response(client, system_prompt, user_prompt)
                    st.markdown(answer)
                except Exception as e:
                    st.error(f"Failed to answer question: {e}")