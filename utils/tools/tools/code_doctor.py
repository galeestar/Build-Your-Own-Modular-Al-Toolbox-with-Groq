import streamlit as st
from utils.groq_client import stream_groq
from utils.state_manager import init_tool_state, save_to_history, render_history_and_export

TOOL_KEY = "code_doctor_history"

def render(creator_name: str, model: str):
    init_tool_state(TOOL_KEY)

    st.header("🩺 Code Doctor")
    st.caption(f"Built by **{creator_name}** • Paste buggy code for instant diagnosis & fix")

    code_snippet = st.text_area("Paste your code snippet:", height=150, placeholder="def add(a, b)\n    return a + b")

    if st.button("Diagnose & Fix", type="primary", use_container_width=True):
        if not code_snippet.strip():
            st.warning("Paste some code first.")
            return

        system_prompt = (
            f"You are {creator_name}'s Code Doctor. Identify the bug in 2 bullet points, "
            "then provide the corrected code block."
        )
        diagnosis = st.write_stream(stream_groq(system_prompt, code_snippet, model=model))

        save_to_history(TOOL_KEY, {
            "snippet": code_snippet.strip()[:40],
            "diagnosis": diagnosis,
            "summary": diagnosis
        })

    render_history_and_export(TOOL_KEY, title_field="snippet", file_prefix="code_doctor")
