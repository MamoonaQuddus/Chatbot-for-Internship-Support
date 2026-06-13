import streamlit as st
from src.chatbot import answer_question

st.set_page_config(
    page_title="Internship AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------

st.markdown("""
<style>

.block-container{
    max-width:1000px;
    padding-top:2rem;
}

.hero {
    text-align:center;
    padding:30px;
    border-radius:20px;
    background: linear-gradient(
        135deg,
        rgba(139,92,246,0.2),
        rgba(59,130,246,0.2)
    );
    border:1px solid rgba(255,255,255,0.1);
    margin-bottom:25px;
}

.metric-card {
    padding:15px;
    border-radius:15px;
    background:rgba(255,255,255,0.05);
    border:1px solid rgba(255,255,255,0.1);
}

[data-testid="stChatMessage"]{
    border-radius:15px;
    padding:10px;
}

.stChatInputContainer{
    border-radius:20px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Session State
# -----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "score" not in st.session_state:
    st.session_state.score = 0.0

# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.title("🤖 Internship AI")

    st.success("🟢 System Online")

    st.divider()

    st.markdown("### 🚀 Tech Stack")

    st.markdown("""
    - Streamlit
    - Hugging Face
    - Sentence Transformers
    - Cosine Similarity Search
    """)

    st.divider()

    st.markdown("### 📌 Example Questions")

    st.markdown("""
    - Do interns get paid?
    - How do I apply?
    - Can I extend my internship?
    - What documents do I need?
    - How do I contact my mentor?
    """)

# -----------------------------
# Hero Section
# -----------------------------

st.markdown("""
<div class="hero">

# 🤖 Internship AI Assistant

### Semantic Search Powered Internship Support Chatbot

Get instant answers about internships, onboarding,
benefits, schedules, mentors and applications.

</div>
""", unsafe_allow_html=True)

# -----------------------------
# Quick Questions
# -----------------------------

st.markdown("### ⚡ Quick Start")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("💰 Do interns get paid?"):
        st.session_state.quick_prompt = "Do interns get paid?"

with col2:
    if st.button("📅 Internship start date"):
        st.session_state.quick_prompt = "When does internship start?"

with col3:
    if st.button("📄 Required documents"):
        st.session_state.quick_prompt = "What documents do I need before starting?"

# -----------------------------
# Display Chat History
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# -----------------------------
# Handle Quick Prompt
# -----------------------------

if "quick_prompt" in st.session_state:

    prompt = st.session_state.quick_prompt
    del st.session_state.quick_prompt

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    answer, score = answer_question(prompt)

    st.session_state.score = score

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

# -----------------------------
# Chat Input
# -----------------------------

prompt = st.chat_input(
    "Ask anything about internships..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    answer, score = answer_question(prompt)

    st.session_state.score = score

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    st.rerun()

# -----------------------------
# Dashboard Metrics
# -----------------------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Confidence",
        f"{st.session_state.score:.2f}"
    )

with col2:
    st.metric(
        "Knowledge Base",
        "75 Entries"
    )

with col3:
    st.metric(
        "Status",
        "Online"
    )

# -----------------------------
# Confidence Meter
# -----------------------------

st.markdown("### 🎯 AI Confidence")

st.progress(
    min(st.session_state.score, 1.0)
)

if st.session_state.score > 0.80:
    st.success("High Confidence Response")

elif st.session_state.score > 0.60:
    st.warning("Medium Confidence Response")

elif st.session_state.score > 0:
    st.error("Low Confidence Response")