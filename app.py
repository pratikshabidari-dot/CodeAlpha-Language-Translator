import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(
    page_title="Language Translator",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 AI Language Translator")
st.markdown("### Translate text into multiple languages instantly")

languages = {
    "English": "en",
    "Hindi": "hi",
    "Kannada": "kn",
    "Marathi": "mr",
    "Tamil": "ta",
    "Telugu": "te",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja"
}

text = st.text_area(
    "Enter your text",
    height=180
)

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("Source Language", list(languages.keys()))

with col2:
    target = st.selectbox("Target Language", list(languages.keys()), index=2)

if st.button("🌍 Translate", use_container_width=True):

    if text.strip():

        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        st.success("Translation Completed ✅")

        st.text_area(
            "Translated Text",
            translated,
            height=180
        )

    else:
        st.warning("Please enter some text.")

st.markdown("---")
st.caption("Developed for CodeAlpha AI Internship")