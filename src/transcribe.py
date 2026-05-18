import os
import sys
from typing import Optional

import whisper
from dotenv import load_dotenv

load_dotenv()


def transcribe_audio(file_path: str, model_name: Optional[str] = None) -> str:
    """Transcribes spoken language in an audio file to plain text using OpenAI Whisper."""
    model_name = model_name or os.getenv("WHISPER_MODEL", "base")
    model = whisper.load_model(model_name)
    result = model.transcribe(file_path)
    return result["text"]


if __name__ == "__main__":
    text = transcribe_audio(sys.argv[1])
    print("Transcription:\n", text)
