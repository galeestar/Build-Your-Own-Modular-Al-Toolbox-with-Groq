import streamlit as st
from utils.groq_client import stream_groq
from utils.state_manager import init_tool_state, save_to_history, render_history_and_export

TOOL_KEY = "math_genie_history"

def render(creator_name: str, model: str):
    init_tool_state(TOOL_KEY)

    st.header("🧮 Number Ninja (Math Genie)")
    st.caption(f"Architected by **{creator_name}** • Real-time step-by-step reasoning")

    ranks = {
        "🌱 Cadet (Foundations)": "Explain simply using everyday analogies. Avoid jargon.",
        "⚔️ Tactician (High School)": "Show clean, numbered algebraic or geometric steps.",
        "👑 Grandmaster (University)": "Use formal mathematical notation, proofs, and edge-case checks."
    }

    col1, col2 = st.columns([2, 1])
    with col1:
        selected_rank = st.selectbox("Select Difficulty Rank:", list(ranks.keys()))
    with col2:
        show_hint_only = st.toggle("Hint Mode Only", help="Guides you without spoiling the final answer")

    problem = st.text_area("Enter your math problem:", placeholder="e.g., Find the derivative of f(x) = 3x^3 - 5x + 2")

    if st.button("Solve Problem", type="primary", use_container_width=True):
        if not problem.strip():
            st.warning("Please enter a math problem.")
            return

        mode_instruction = "Give ONLY a helpful nudge and the first step. Do NOT reveal the final answer." if show_hint_only else "Provide the full step-by-step solution and highlight the final answer."
        system_prompt = (
            f"You are {creator_name}'s Math Genie. {ranks[selected_rank]} "
            f"{mode_instruction} Use clean LaTeX ($...$ or $$...$$) for equations."
        )

        st.markdown("### Solution")
        full_response = st.write_stream(stream_groq(system_prompt, problem, model=model))

        save_to_history(TOOL_KEY, {
            "problem": problem.strip(),
            "rank": selected_rank,
            "solution": full_response,
            "summary": f"**Rank:** {selected_rank}\n\n{full_response}"
        })

    render_history_and_export(TOOL_KEY, title_field="problem", file_prefix="math_genie")
