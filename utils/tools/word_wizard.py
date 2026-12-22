import streamlit as st
from utils.groq_client import ask_groq_json
from utils.state_manager import init_tool_state, save_to_history, render_history_and_export

TOOL_KEY = "word_wizard_history"

def render(creator_name: str, model: str):
    init_tool_state(TOOL_KEY)

    st.header("🪄 Word Wizard")
    st.caption(f"Curated by **{creator_name}** • Instant plain-English definitions & synonyms")

    col1, col2 = st.columns([3, 1])
    with col1:
        word = st.text_input("Enter any word or phrase:", placeholder="e.g., Ubiquitous")
    with col2:
        tone = st.selectbox("Context:", ["Everyday", "Academic", "Business"])

    if st.button("Decode Word", type="primary", use_container_width=True):
        if not word.strip():
            st.warning("Enter a word to decode.")
            return

        with st.spinner("Casting vocabulary spell..."):
            system_prompt = (
                f"You are {creator_name}'s Word Wizard. Explain words for a '{tone}' context. "
                "Return a JSON object with exact keys: "
                "'word', 'part_of_speech', 'simple_explanation' (1 simple sentence), "
                "'example_sentence' (1 clear sentence), and 'synonyms' (a list of exactly 2 strings)."
            )
            data = ask_groq_json(system_prompt, f"Word: {word.strip()}", model=model)

        # Render Rich UI Card
        st.subheader(f"✨ {data.get('word', word).capitalize()}  `{data.get('part_of_speech', '')}`")
        st.info(f"**Simple Meaning:** {data.get('simple_explanation', '')}")
        st.success(f"**Example:** *\"{data.get('example_sentence', '')}\"*")

        syns = data.get("synonyms", [])
        if len(syns) >= 2:
            c1, c2 = st.columns(2)
            c1.metric("Synonym 1", syns[0].capitalize())
            c2.metric("Synonym 2", syns[1].capitalize())

        syn_str = ", ".join(syns)
        save_to_history(TOOL_KEY, {
            "word": word.strip().capitalize(),
            "meaning": data.get("simple_explanation", ""),
            "example": data.get("example_sentence", ""),
            "synonyms": syn_str,
            "summary": f"- **Meaning:** {data.get('simple_explanation')}\n- **Example:** {data.get('example_sentence')}\n- **Synonyms:** {syn_str}"
        })

    render_history_and_export(TOOL_KEY, title_field="word", file_prefix="word_wizard")
