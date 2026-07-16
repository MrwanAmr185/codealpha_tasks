import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

languages = GoogleTranslator().get_supported_languages(as_dict= True)


st.title("Language Translation Tool")

text = st.text_area("Enter text to translate")

target_lang = st.selectbox("Choose target language",  list(languages.keys()))

if st.button("Translate"):
    if text.strip() == "":
        st.warning ("Please enter text to translate")
        
    else:
        st.session_state.result = GoogleTranslator(source= 'auto' , target= target_lang.lower()).translate(text)
        st.session_state.lang = languages[target_lang]

if "result" in st.session_state:
    st.write("Translation: ")
    st.code(st.session_state.result)
  
    gtts_lang_fix = {
        "zh-CN": "zh",
        "zh-TW": "zh-TW", 
        "iw": "iw",}

    if st.button("Listen"):
        try:
            lang_code = st.session_state.lang
            lang_code = gtts_lang_fix.get(lang_code , lang_code)
            tts = gTTS(text= st.session_state.result, lang= lang_code)
            tts.save("output.mp3")
            st.audio("output.mp3")
            os.remove("output.mp3")
        except Exception:
            st.warning("Text to speech not supported for this language")