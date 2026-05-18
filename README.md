# volgapartners_assessment_repo

Audio ingestion and speech-to-text pipeline built with [OpenAI Whisper](https://github.com/openai/whisper). Validates input audio, transcribes to plain text, and returns timestamped segments for downstream NLP or analytics.
## This is Loom Video in which I explained the code
```
https://www.loom.com/share/5e75e3e34a4444ee8dfafcc752e4e7cb

```

## Project layout

```
volgapartners_assessment/
├── .env.example          # Template for environment variables
├── .env                  # Local config (not committed)
├── requirements.txt
├── src/
│   ├── load_audio.py           # Format validation & path resolution
│   ├── transcribe.py           # Plain-text transcription
│   └── transcribe_timestamps.py # Segment-level timestamps
├── scripts/
│   └── create_sample_audio.py  # Generates a minimal WAV for smoke tests
└── samples/
    └── test_silence.wav        # Generated locally (optional in repo)
```

## Prerequisites

- Python 3.10+
- [FFmpeg](https://ffmpeg.org/) on your `PATH` (required by Whisper for decoding)

```powershell
# Windows (winget)
winget install Gyan.FFmpeg
```

## Setup

```powershell
cd volgapartners_assessment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

Edit `.env` if you want a different model (`tiny`, `base`, `small`, `medium`, `large`).

## Usage

**1. Validate audio**

```powershell
python -m src.load_audio path\to\audio.wav
```

**2. Transcribe to text**

```powershell
python -m src.transcribe path\to\audio.wav
```

**3. Transcribe with timestamps (JSON)**

```powershell
python -m src.transcribe_timestamps path\to\audio.wav
```

**Smoke test (minimal sample file)**

```powershell
python scripts/create_sample_audio.py
python -m src.load_audio samples\test_silence.wav
python -m src.transcribe samples\test_silence.wav
python -m src.transcribe_timestamps samples\test_silence.wav
```

> The bundled silence sample only exercises the pipeline. Use real speech (WAV/MP3/M4A/FLAC/OGG) for meaningful transcriptions.

## Supported formats

`.wav`, `.mp3`, `.m4a`, `.flac`, `.ogg`

## Environment variables

| Variable        | Default   | Description                          |
|----------------|-----------|--------------------------------------|
| `WHISPER_MODEL` | `base`    | Whisper checkpoint size              |
| `OUTPUT_DIR`    | `outputs` | Reserved for future export features  |

## License

Assessment submission — Volga Partners.
