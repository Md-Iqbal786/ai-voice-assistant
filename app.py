import os
from io import BytesIO

import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from gtts import gTTS

st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎙️",
    layout="centered"
)


load_dotenv()

groq_api_key = os.getenv("groq_api_key")

if not groq_api_key:
    st.error("GROQ_API_KEY was not found in the .env file.")
    st.stop()

client = Groq(api_key=groq_api_key)

def generate_ai_response(question):
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI voice assistant. "
                    "Answer clearly and concisely using simple language."
                )
            },
            {
                "role": "user",
                "content": question
            }
        ],
        model="openai/gpt-oss-120b",
        temperature=0.3,
        max_tokens=300
    )

    return chat_completion.choices[0].message.content

def convert_text_to_speech(text):
    audio_buffer = BytesIO()

    speech = gTTS(
        text=text,
        lang="en"
    )

    speech.write_to_fp(audio_buffer)
    audio_buffer.seek(0)

    return audio_buffer

st.title("🎙️ AI Voice Assistant")

# ---------------- UI SECTION ----------------
# Replace your old UI code (from the first st.markdown CSS block to the footer)
# with this. Keep your imports, st.set_page_config, `client`,
# generate_ai_response() and convert_text_to_speech() above it.

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,600&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap');

.stApp {
    background: #F4F1EA;
    color: #1E2A26;
}

.stApp p, .stApp li, .stApp label, .stApp button {
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }

.block-container {
    max-width: 720px;
    padding-top: 3.5rem;
}

/* ---------- Header panel ---------- */
.banner {
    background: #173F35;
    border-radius: 24px;
    padding: 34px 34px 30px;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    gap: 20px;
}

.stApp .banner h1 {
    font-family: 'Fraunces', serif;
    font-size: clamp(28px, 5vw, 38px);
    font-weight: 600;
    line-height: 1.15;
    color: #F8F3E6;
    padding: 0;
    margin: 0 0 10px;
}

.stApp .banner p {
    color: #B9CFC5;
    margin: 0;
}

/* Small sound-wave mark */
.wave {
    display: flex;
    align-items: center;
    gap: 5px;
    height: 56px;
}

.wave i {
    width: 5px;
    border-radius: 5px;
    background: #F2B84B;
}

/* ---------- Recorder ---------- */
.st-key-recorder { margin-top: 10px; }

.st-key-recorder [data-testid="stWidgetLabel"] {
    justify-content: center;
    margin-bottom: 8px;
}

/* The recorder bar */
.st-key-recorder [data-testid="stAudioInput"] > div {
    background: #FFFFFF;
    border: 1px solid #E2DDD0;
    border-radius: 999px;
    min-height: 76px;
    padding: 10px 22px 10px 12px;
    align-items: center;
    box-shadow: 0 12px 30px rgba(23, 63, 53, 0.12);
    transition: border-color 0.2s, box-shadow 0.2s;
}

.st-key-recorder [data-testid="stAudioInput"] > div:hover {
    border-color: #173F35;
    box-shadow: 0 16px 36px rgba(23, 63, 53, 0.18);
}

/* Round microphone button */
.st-key-recorder [data-testid="stAudioInput"] > div button:first-of-type {
    width: 54px;
    height: 54px;
    min-width: 54px;
    border-radius: 50%;
    background: #173F35;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: transform 0.15s, background 0.15s;
}

.st-key-recorder [data-testid="stAudioInput"] > div button:first-of-type:hover {
    background: #24594B;
    transform: scale(1.06);
}

.st-key-recorder [data-testid="stAudioInput"] > div button:first-of-type * {
    color: #FFFFFF !important;
}

.st-key-recorder [data-testid="stAudioInputWaveformTimeCode"] {
    background: #F4F1EA;
    color: #173F35;
    border-radius: 999px;
    padding: 4px 12px;
    font-size: 13px;
}

/* ---------- Panels ---------- */
.st-key-question,
.st-key-answer,
.st-key-listen {
    background: #FFFDF8;
    border: 1px solid #E6E0D3;
    border-radius: 18px;
    padding: 20px 24px;
    box-shadow: 0 2px 10px rgba(30, 42, 38, 0.05);
}

/* Your question sits to the right, like a chat */
.st-key-question {
    background: #E3ECE5;
    border-color: #D3E0D6;
    border-bottom-right-radius: 4px;
    width: 88% !important;
    margin-left: auto;
}

.st-key-answer { border-top-left-radius: 4px; }

.label {
    font-family: 'Fraunces', serif;
    font-size: 17px;
    font-weight: 600;
    color: #173F35;
    margin-bottom: 2px;
}

.st-key-question p,
.st-key-answer p,
.st-key-answer li {
    font-size: 16px;
    line-height: 1.75;
    color: #1E2A26;
}

[data-testid="stWidgetLabel"] p {
    font-weight: 600;
    color: #173F35;
}

audio {
    width: 100%;
    height: 42px;
}

.hint {
    text-align: center;
    color: #6F7A74;
    font-size: 15px;
    padding: 18px 10px;
}

.foot {
    text-align: center;
    color: #8B928D;
    font-size: 13px;
    margin-top: 44px;
}

@media (max-width: 520px) {
    .banner { padding: 26px 22px; }
    .wave { display: none; }
    .st-key-question { width: 100% !important; }
}
</style>
""", unsafe_allow_html=True)


def label(text):
    st.markdown(f'<div class="label">{text}</div>', unsafe_allow_html=True)


# Header
st.markdown("""
<div class="banner">
    <div>
        <h1>Voice AI Assistant</h1>
        <p>Speak naturally. Get intelligent answers instantly.</p>
    </div>
    <div class="wave">
        <i style="height:14px"></i><i style="height:30px"></i><i style="height:52px"></i>
        <i style="height:24px"></i><i style="height:40px"></i><i style="height:18px"></i>
    </div>
</div>
""", unsafe_allow_html=True)


# Recording section
with st.container(key="recorder"):
    audio_value = st.audio_input("Record your question")


if audio_value is not None:

    audio_bytes = audio_value.getvalue()

    if not audio_bytes:
        st.warning("No audio recorded. Please try again.")
        st.stop()

    st.audio(audio_bytes, format="audio/wav")

    try:
        with st.spinner("Transcribing..."):

            transcription = client.audio.transcriptions.create(
                file=("recording.wav", audio_bytes),
                model="whisper-large-v3-turbo",
                response_format="json",
                temperature=0.0
            )

        transcribed_text = getattr(transcription, "text", "").strip()

    except Exception as e:
        st.error(f"Transcription failed: {e}")
        st.stop()

    if transcribed_text:

        with st.container(key="question"):
            label("You asked")
            st.write(transcribed_text)

        try:
            with st.spinner("Writing a reply..."):
                ai_response = generate_ai_response(transcribed_text)

            if not ai_response or not ai_response.strip():
                st.error("Could not generate a response.")
                st.stop()

            with st.container(key="answer"):
                label("Answer")
                st.write(ai_response)

            with st.spinner("Preparing audio..."):
                response_audio = convert_text_to_speech(ai_response)

            with st.container(key="listen"):
                label("Listen to the reply")
                st.audio(response_audio.getvalue(), format="audio/mp3")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    else:
        st.warning("No speech detected. Please record again.")


else:

    st.markdown(
        '<div class="hint">Press the microphone, ask your question, then press stop.</div>',
        unsafe_allow_html=True
    )


st.markdown(
    '<div class="foot">Powered by Groq, Whisper and Google Text-to-Speech</div>',
    unsafe_allow_html=True
)