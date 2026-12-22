import streamlit as st
from tools import math_genie, word_wizard, code_doctor

# ==========================================
# TODO 1: YOUR IDENTITY
# ==========================================
CREATOR_NAME = "Kemi"
APP_TITLE = f"{CREATOR_NAME}'s AI Command Center"
SIDEBAR_TITLE = f"⚡ {CREATOR_NAME}'s Toolbox"

st.set_page_config(page_title=APP_TITLE, page_icon="⚡", layout="centered")

# ==========================================
# SIDEBAR & ROUTING REGISTRY
# ==========================================
st.sidebar.title(SIDEBAR_TITLE)
st.sidebar.caption("Modular Multi-Tool Suite powered by Groq")

# Adding a tool = 1 module import + 1 dictionary entry
TOOL_REGISTRY = {
    "🧮 Number Ninja (Math)": math_genie.render,
    "🪄 Word Wizard (Vocab)": word_wizard.render,
    "🩺 Code Doctor (Debug)": code_doctor.render,
}

selected_tool = st.sidebar.radio("Choose a Tool:", list(TOOL_REGISTRY.keys()))

st.sidebar.divider()
selected_model = st.sidebar.selectbox(
    "Groq Engine:",
    ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768"],
    help="Switch between high-intelligence (70B) and ultra-fast (8B) models."
)

# Run the selected tool
TOOL_REGISTRY[selected_tool](creator_name=CREATOR_NAME, model=selected_model)
