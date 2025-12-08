# Contributing

Thanks for checking out **Supertonic On-Device TTS Studio**! Community voices, presets, and fixes are welcome. This guide explains how to get set up, what kinds of contributions we’re looking for, and how to ship changes smoothly.

## Getting started

1. **Fork and clone**
   ```bash
   git clone https://github.com/<you>/blank-app.git
   cd blank-app
   ```
2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   - Optional: `pip install -r requirements.lock` to get the exact versions we test with.
4. **Run the app locally**
   ```bash
   streamlit run streamlit_app.py
   ```

The first launch downloads the ONNX checkpoints + Whisper weights (~500 MB). They’re cached under `.streamlit` and `assets/`.

## Development checklist

- **Formatting/Linting:** follow the repo’s existing style (black-like formatting, trailing commas, descriptive helper functions). Run `ruff` or `black` locally if you have them—otherwise ensure the diff is clean.
- **Tests/manual verification:** for UI changes, `streamlit run streamlit_app.py` and smoke-test dictation + TTS flows. Mention what you tested in the PR description.
- **Large files:** don’t commit model weights or audio artifacts. Use `.gitignore`d folders (`assets/`, `.streamlit/`, etc.).
- **Docs:** update `README.md` when adding user-facing features. Add screenshots/GIFs to `docs/` if relevant.

## Submitting changes

1. Create a feature branch: `git checkout -b feat/my-change`.
2. Commit with clear messages: `git commit -m "Add XYZ dictation option"`.
3. Push to your fork and open a pull request against `main`.
4. Fill out the PR template (if available) or include:
   - Summary of changes
   - Testing steps
   - Any follow-up TODOs or known limitations

## Reporting issues / feature ideas

- Use GitHub Issues with labels (`bug`, `enhancement`, `question`, etc.).
- Include OS info, Python version, and logs/tracebacks when reporting bugs.
- For voice preset contributions, attach the preset JSON and describe licensing if it’s not derived from Supertone’s official styles.

## Release process

Releases are tagged from `main`:

1. Update the `VERSION` file (semantic versioning: `MAJOR.MINOR.PATCH`).
2. Regenerate `requirements.lock` (see below).
3. Commit with message `chore: release vX.Y.Z`.
4. Tag the commit: `git tag -a vX.Y.Z -m "Release X.Y.Z"` and push tags (`git push --tags`).
5. Publish release notes on GitHub summarizing highlights + contributors.

### Refreshing `requirements.lock`

```bash
pip install -r requirements.txt
pip freeze --exclude-editable > requirements.lock
```

This ensures repeatable installs for CI or reproducible builds.

Thanks again for contributing—excited to see what you build! 🎙️

