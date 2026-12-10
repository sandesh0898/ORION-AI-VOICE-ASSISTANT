import os
import io
import streamlit as st
import speech_recognition as sr
from gtts import gTTS
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Load Streamlit Cloud secret when deployed
try:
    if "GEMINI_API_KEY" in st.secrets:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
except Exception:
    pass

from ai_engine import ask_gemini


st.set_page_config(
    page_title="ORION AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 ORION AI Assistant")
st.write("Your personal AI voice assistant")

st.info("Type your question or record your voice.")

# Text input
typed_question = st.text_input("Enter your question:")

# Voice input through the browser
audio_file = st.audio_input("Or record your question:")

if st.button("Ask ORION"):

    question = typed_question.strip()

    # Convert recorded audio into text
    if not question and audio_file is not None:
        recognizer = sr.Recognizer()

        try:
            with sr.AudioFile(io.BytesIO(audio_file.getvalue())) as source:
                audio = recognizer.record(source)

            question = recognizer.recognize_google(audio)

            st.write("You said:", question)

        except sr.UnknownValueError:
            st.error("Sorry, I couldn't understand your voice.")
            st.stop()

        except Exception as error:
            st.error(f"Voice recognition error: {error}")
            st.stop()

    if not question:
        st.warning("Please type or record a question.")
        st.stop()

    # Get Gemini response
    with st.spinner("ORION is thinking..."):
        response = ask_gemini(question)

    st.subheader("Your question")
    st.write(question)

    st.subheader("ORION's answer")
    st.write(response)

    # Convert answer into speech
    try:
        speech = gTTS(text=response, lang="en")
        audio_bytes = io.BytesIO()
        speech.write_to_fp(audio_bytes)

        st.audio(audio_bytes.getvalue(), format="audio/mp3")

    except Exception as error:
        st.warning(f"Could not generate speech: {error}")