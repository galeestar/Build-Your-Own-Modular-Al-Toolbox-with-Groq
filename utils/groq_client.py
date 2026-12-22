import streamlit as st
import json
from datetime import datetime

def init_tool_state(tool_key: str):
    if tool_key not in st.session_state:
        st.session_state[tool_key] = []

def save_to_history(tool_key: str, entry: dict):
    entry["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    st.session_state[tool_key].insert(0, entry) # Newest first

def render_history_and_export(tool_key: str, title_field: str, file_prefix: str):
    history = st.session_state.get(tool_key, [])
    if not history:
        return

    st.divider()
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader(f"📜 Saved History ({len(history)})")
    with col2:
        if st.button("Clear History", key=f"clear_{tool_key}", use_container_width=True):
            st.session_state[tool_key] = []
            st.rerun()

    # Export Buttons
    exp_col1, exp_col2 = st.columns(2)
    with exp_col1:
        st.download_button(
            label="📥 Download JSON",
            data=json.dumps(history, indent=2),
            file_name=f"{file_prefix}_history.json",
            mime="application/json",
            use_container_width=True,
        )
    with exp_col2:
        md_lines = [f"### {item.get(title_field, 'Entry')} ({item['timestamp']})\n{item.get('summary', '')}\n" for item in history]
        st.download_button(
            label="📥 Download Markdown",
            data="\n---\n".join(md_lines),
            file_name=f"{file_prefix}_history.md",
            mime="text/markdown",
            use_container_width=True,
        )

    # Render Expanders
    for idx, item in enumerate(history):
        label = f"**{item.get(title_field, 'Item')[:45]}** — *{item['timestamp']}*"
        with st.expander(label):
            for k, v in item.items():
                if k not in [title_field, "timestamp", "summary"]:
                    st.markdown(f"**{k.replace('_', ' ').title()}:** {v}")
