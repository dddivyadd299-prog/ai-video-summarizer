import io
import streamlit as st
from google import genai
from google.genai import types
from gtts import gTTS

st.title("AI Video Summarizer")

api_key = st.text_input("Gemini API key", type="password")
url = st.text_input("YouTube video link")
lang = st.selectbox("Summary language", ["English", "Tamil", "Hindi"])
codes = {"English": "en", "Tamil": "ta", "Hindi": "hi"}

if st.button("Summarize"):
    if not api_key or not url:
        st.warning("Enter the API key and the video link.")
    else:
        try:
            with st.spinner("Summarizing the video..."):
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=types.Content(parts=[
                        types.Part(file_data=types.FileData(file_uri=url)),
                        types.Part(text=(
                            f"Summarize this video in detail in {lang}. "
                            "Cover the main points step by step. "
                            "Use plain text only, no markdown symbols."
                        )),
                    ]),
                )
                summary = response.text

            st.subheader("Summary")
            st.write(summary)

            audio = io.BytesIO()
            gTTS(summary, lang=codes[lang]).write_to_fp(audio)
            st.subheader("Voice")
            st.audio(audio.getvalue(), format="audio/mp3")
        except Exception as e:
            st.error(f"Error: {e}")