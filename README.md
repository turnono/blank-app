# 🎙️ Supertonic On-Device TTS Studio

[![Version](https://img.shields.io/badge/version-0.1.0-blue.svg)](VERSION)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io)

A local-first Streamlit app that wraps [Supertone's Supertonic](https://github.com/supertone-inc/supertonic) ONNX release.  
Drop in your narration script, pick a preset voice, and generate lifelike speech entirely on your machine—no API keys or cloud calls.

![UI preview](docs/ui.svg)

## Features

- 🔊 Four ready-to-use Supertonic voices (2× female, 2× male)
- 📝 Long-form aware chunking for natural pacing, with a toggle to keep everything in a single take
- 🎤 Optional on-device voice dictation: record speech and have Whisper transcribe it straight into the script box
- 🎚️ Controls for denoising steps and speech speed
- 💾 Downloadable WAV output plus built-in playback
- 📦 Automatic model & preset download from Hugging Face on first run (cached in `assets/`)

## Getting started

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The first launch pulls ~400 MB of ONNX checkpoints and voice styles from [`hf.co/Supertone/supertonic`](https://huggingface.co/Supertone/supertonic) and stores them under `assets/`. Subsequent runs reuse the cached files.
> Need reproducible environments? Install `requirements.lock` instead of the unconstrained list.

## Voice dictation

The main text box now doubles as a destination for on-device speech recognition:

1. Scroll to the **Voice dictation (beta)** panel.
2. Record audio with the built-in microphone (or upload a short clip) via Streamlit’s `st.audio_input`.
3. Pick the Whisper model size (tiny/base/small; larger models are slower but more accurate).
4. Click **Transcribe speech into script** and choose whether to append or replace the existing text.

Everything runs offline using [`faster-whisper`](https://github.com/guillaumekln/faster-whisper); the first run downloads the selected model into Streamlit’s cache, subsequent runs reuse it.
The recorder accepts WAV, MP3, M4A, and most browser-friendly formats—if the built-in decoder can’t read it, the app transparently falls back to PyAV/FFmpeg for conversion.

## Contributing

Contributions are welcome! See [`CONTRIBUTING.md`](CONTRIBUTING.md) for setup instructions, coding guidelines, and the lightweight release process. TL;DR:

- Fork → feature branch → PR against `main`
- Don’t commit model weights or generated audio
- Update docs/screenshots when you change the UI

## Releases

- Semantic version stored in [`VERSION`](VERSION). Update it, commit, and tag (`vX.Y.Z`) when shipping a release.
- Regenerate [`requirements.lock`](requirements.lock) via `pip freeze --exclude-editable > requirements.lock` so downstream installs are reproducible.
- Publish GitHub release notes summarizing changes + testing status.

## Custom voices

Supertonic voice presets are simple JSON files. To add your own:

1. Drop the preset (e.g., `MyVoice.json`) into `assets/voice_styles/`.
2. Restart the Streamlit server.
3. The new voice automatically appears in the selector.

## Credits & licenses

- Sample code is based on the official MIT-licensed Supertonic helper scripts.
- ONNX checkpoints and voice styles originate from the [`Supertone/supertonic`](https://huggingface.co/Supertone/supertonic) release and follow the OpenRAIL-M model license.
