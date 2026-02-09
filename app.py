import streamlit as st

from config import load_config
from mistral_client import MistralTranslator
from ui_text import EN_MODE_DESCRIPTION, ES_MODE_DESCRIPTION

# =========================
# LOAD CONFIG
# =========================

try:
    MISTRAL_API_KEY, MISTRAL_AGENT_ID = load_config()
except RuntimeError as e:
    st.error(str(e))
    st.stop()

# =========================
# STREAMLIT CONFIG
# =========================

st.set_page_config(
    page_title="2 Humans · 1 AI (Translate / Explain)",
    layout="wide"
)

# =========================
# CLIENT
# =========================

translator = MistralTranslator(
    api_key=MISTRAL_API_KEY,
    agent_id=MISTRAL_AGENT_ID
)

# =========================
# SESSION STATE
# =========================

if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================
# UI
# =========================

st.title("🗣️ 2 Humans · 1 AI (Translate / Explain)")

col_a_desc, col_b_desc = st.columns(2)

with col_a_desc:
    st.markdown(EN_MODE_DESCRIPTION)

with col_b_desc:
    st.markdown(ES_MODE_DESCRIPTION)

col_a, col_b = st.columns(2)

# =========================
# HUMAN A — ENGLISH
# =========================

with col_a:
    st.subheader("Human A — English 🇬🇧")

    mode_a = st.radio(
        "Mode",
        ["translate", "explain"],
        horizontal=True,
        key="mode_a"
    )

    for msg in st.session_state.messages:
        st.markdown(f"**{msg['speaker']}:** {msg['en']}")

    text_a = st.chat_input("Type in English…", key="input_a")

    if text_a:
        es = translator.process(text_a, "Spanish", mode_a)
        st.session_state.messages.append({
            "speaker": "A",
            "en": text_a,
            "es": es,
            "mode": mode_a
        })
        st.rerun()

# =========================
# HUMAN B — SPANISH
# =========================

with col_b:
    st.subheader("Human B — Spanish 🇪🇸")

    mode_b = st.radio(
        "Modo",
        ["translate", "explain"],
        horizontal=True,
        key="mode_b"
    )

    for msg in st.session_state.messages:
        st.markdown(f"**{msg['speaker']}:** {msg['es']}")

    text_b = st.chat_input("Escribe en español…", key="input_b")

    if text_b:
        en = translator.process(text_b, "English", mode_b)
        st.session_state.messages.append({
            "speaker": "B",
            "en": en,
            "es": text_b,
            "mode": mode_b
        })
        st.rerun()