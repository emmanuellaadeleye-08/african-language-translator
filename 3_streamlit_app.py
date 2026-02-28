# PART 3: Streamlit Web App
# Created by Adeleye Emmanuella

import streamlit as st

# Dictionary from Part 1
translations = {
    "Yoruba": {
        "ọmọ": "child",
        "ilé": "house",
        "ọkàn": "heart",
        "omi": "water",
        "ọjọ́": "day",
        "báwo ni": "how are you",
        "adìẹ": "chicken"
    },
    "Igbo": {
        "nwa": "child",
        "ụlọ": "house",
        "obi": "heart",
        "mmiri": "water",
        "ụbọchị": "day",
        "nọọ": "hello",
        "ọkụkọ": "chicken"
    },
    "Hausa": {
        "yaro": "child",
        "gida": "house",
        "zuciya": "heart",
        "ruwa": "water",
        "rana": "day",
        "sannu": "hello",
        "kaza": "chicken"
    },
    "Swahili": {
        "mtoto": "child",
        "nyumba": "house",
        "moyo": "heart",
        "maji": "water",
        "siku": "day",
        "hujambo": "hello",
        "kuku": "chicken"
    },
    "Zulu": {
        "ingane": "child",
        "indlu": "house",
        "inhliziyo": "heart",
        "amanzi": "water",
        "usuku": "day",
        "sawubona": "hello",
        "inkukhu": "chicken"
    }
}

# Page config
st.set_page_config(
    page_title="African Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Title
st.title("🌍 African Language to English Translator")
st.markdown("---")
st.markdown("### 👋🏾 Created by: Adeleye Emmanuella")
st.markdown("---")

# Language selection
selected_lang = st.selectbox(
    "📌 Select an African language:",
    options=list(translations.keys())
)

# Word input
word = st.text_input(
    f"🔤 Enter a word in {selected_lang}:",
    placeholder="e.g., ọmọ, nwa, yaro..."
)

# Translate button
if st.button("🔄 TRANSLATE"):
    if not word:
        st.warning("⚠️ Please enter a word to translate!")
    else:
        clean_word = word.strip().lower()
        translation = translations[selected_lang].get(clean_word)

        if translation:
            st.success(f"### ✅ Translation: **{translation}**")
        else:
            st.error(f"❌ Sorry, '{word}' not found in {selected_lang} dictionary!")

# Footer
st.markdown("---")
st.markdown("🔤 Type any word from 5 African languages and get instant English translation!")