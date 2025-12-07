import io
import time
from pathlib import Path

import soundfile as sf
import streamlit as st

from supertonic_tts import (
    DEFAULT_SAMPLE_TEXT,
    chunk_text,
    ensure_assets,
    load_text_to_speech,
    load_voice_style,
    preset_voice_style_paths,
)

st.set_page_config(page_title="Supertonic On-Device TTS", page_icon="🎙️")
st.title("🎙️ Supertonic On-Device TTS Studio")
st.caption(
    "Generate high-quality speech locally using Supertone's Supertonic ONNX models. "
    "Everything runs on-device—no API keys or cloud services."
)


@st.cache_resource(show_spinner="Preparing Supertonic assets (first run downloads the ONNX models)...")
def bootstrap_assets() -> str:
    return str(ensure_assets())


try:
    assets_dir = bootstrap_assets()
except Exception as exc:
    st.error(
        "We couldn't download the Supertonic assets. Please check your network "
        f"connection and try again.\n\nDetails: {exc}"
    )
    st.stop()


@st.cache_resource(show_spinner="Loading ONNX Runtime graph... This happens once per session.")
def bootstrap_engine(onnx_dir: str):
    return load_text_to_speech(onnx_dir)


engine = bootstrap_engine(str(Path(assets_dir) / "onnx"))
voice_styles = preset_voice_style_paths(assets_dir)


@st.cache_resource
def get_voice_style(style_path: str):
    return load_voice_style([style_path], verbose=False)


def synthesize_to_wav_bytes(
    text: str, style_path: str, total_step: int, speed: float, chunk_long_form: bool
):
    style = get_voice_style(style_path)
    start = time.perf_counter()
    if chunk_long_form:
        wav, durations = engine(text, style, total_step, speed)
    else:
        wav, durations = engine.batch([text], style, total_step, speed)
    synth_time = time.perf_counter() - start
    trimmed = wav[0, : int(engine.sample_rate * durations[0].item())]
    buffer = io.BytesIO()
    sf.write(buffer, trimmed, engine.sample_rate, format="WAV")
    buffer.seek(0)
    audio_len = len(trimmed) / engine.sample_rate
    return buffer, synth_time, audio_len


SCRIPT_KEY = "supertonic_script"

if SCRIPT_KEY not in st.session_state:
    st.session_state[SCRIPT_KEY] = DEFAULT_SAMPLE_TEXT


with st.sidebar:
    st.header("Generation controls")
    voice_label = st.selectbox("Voice style", list(voice_styles.keys()))
    steps = st.slider("Denoising steps", min_value=2, max_value=10, value=5)
    speed = st.slider(
        "Speech speed",
        min_value=0.8,
        max_value=1.5,
        value=1.05,
        step=0.01,
        help="Values below 1.0 slow the narration down. Values above 1.0 speed it up.",
    )
    auto_pause = st.toggle(
        "Auto chunk long-form text",
        value=True,
        help="Keeps narration natural by automatically inserting soft pauses between long paragraphs.",
    )
    st.caption(f"Assets cached in `{assets_dir}`")


prompt = st.text_area(
    "Narration script",
    key=SCRIPT_KEY,
    height=200,
    help="Paste up to a few paragraphs. Supertonic will automatically chunk long passages for smoother delivery."
    if auto_pause
    else "Batch mode disabled—text will be synthesized as a single block.",
)

col1, col2 = st.columns([1, 1])
generate_clicked = col1.button("Generate speech", type="primary", use_container_width=True)
clear_clicked = col2.button("Reset text", use_container_width=True)

if clear_clicked:
    st.session_state[SCRIPT_KEY] = DEFAULT_SAMPLE_TEXT
    st.rerun()

if generate_clicked:
    cleaned_prompt = prompt.strip()
    if not cleaned_prompt:
        st.warning("Please add some text before generating speech.")
        st.stop()

    chunked_segments = chunk_text(cleaned_prompt) if auto_pause else [cleaned_prompt]

    with st.spinner("Running Supertonic locally..."):
        try:
            audio_buffer, synth_time, audio_len = synthesize_to_wav_bytes(
                cleaned_prompt,
                str(voice_styles[voice_label]),
                steps,
                speed,
                auto_pause,
            )
        except Exception as exc:
            st.error(
                "Supertonic ran into a problem while generating speech. "
                f"Details: {exc}"
            )
            st.stop()

    audio_bytes = audio_buffer.getvalue()
    st.subheader("Result")
    st.audio(audio_bytes, format="audio/wav")

    fname = f"supertonic_{voice_label.split()[0].lower()}_{int(time.time())}.wav"
    st.download_button(
        "Download WAV",
        data=audio_bytes,
        file_name=fname,
        mime="audio/wav",
        use_container_width=True,
    )

    rtf = synth_time / audio_len if audio_len else float("inf")
    st.success(
        f"Synthesized {audio_len:.2f}s of audio in {synth_time:.2f}s "
        f"(RTF {rtf:.2f}×, {len(chunked_segments)} chunk(s))."
    )

    with st.expander("Generation details"):
        st.markdown(
            f"- Voice style: **{voice_label}**\n"
            f"- Denoising steps: **{steps}**\n"
            f"- Speed scale: **{speed:.2f}x**\n"
            f"- Text length: **{len(prompt)} characters**\n"
            f"- Chunked segments: **{len(chunked_segments)}**\n"
        )


st.markdown(
    """
---
**Tip:** Need different voices? Drop additional `*.json` style presets into the `assets/voice_styles`
folder and restart the app—they will automatically appear in the selector.
"""
)
