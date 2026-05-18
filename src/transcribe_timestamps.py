import json
import os
import sys
from typing import Optional

import whisper
from dotenv import load_dotenv

load_dotenv()


def transcribe_with_timestamps(file_path: str, model_name: Optional[str] = None) -> list:
    """Returns transcription segments with start/end timestamps."""
    model_name = model_name or os.getenv("WHISPER_MODEL", "base")
    model = whisper.load_model(model_name)
    result = model.transcribe(file_path)

    segments = []
    for seg in result["segments"]:
        segments.append(
            {
                "start": round(seg["start"], 2),
                "end": round(seg["end"], 2),
                "text": seg["text"].strip(),
            }
        )

    return segments


if __name__ == "__main__":
    segments = transcribe_with_timestamps(sys.argv[1])
    print(json.dumps(segments, indent=2))
