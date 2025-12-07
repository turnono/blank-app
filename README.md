# 🎙️ Supertonic On-Device TTS Studio

A local-first Streamlit app that wraps [Supertone's Supertonic](https://github.com/supertone-inc/supertonic) ONNX release.  
Drop in your narration script, pick a preset voice, and generate lifelike speech entirely on your machine—no API keys or cloud calls.

## Features

- 🔊 Four ready-to-use Supertonic voices (2× female, 2× male)
- 📝 Long-form aware chunking for natural pacing, with a toggle to keep everything in a single take
- 🎚️ Controls for denoising steps and speech speed
- 💾 Downloadable WAV output plus built-in playback
- 📦 Automatic model & preset download from Hugging Face on first run (cached in `assets/`)

## Getting started

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The first launch pulls ~400 MB of ONNX checkpoints and voice styles from [`hf.co/Supertone/supertonic`](https://huggingface.co/Supertone/supertonic) and stores them under `assets/`. Subsequent runs reuse the cached files.

## Custom voices

Supertonic voice presets are simple JSON files. To add your own:

1. Drop the preset (e.g., `MyVoice.json`) into `assets/voice_styles/`.
2. Restart the Streamlit server.
3. The new voice automatically appears in the selector.

## Credits & licenses

- Sample code is based on the official MIT-licensed Supertonic helper scripts.
- ONNX checkpoints and voice styles originate from the [`Supertone/supertonic`](https://huggingface.co/Supertone/supertonic) release and follow the OpenRAIL-M model license.
