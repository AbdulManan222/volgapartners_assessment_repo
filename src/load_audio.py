import sys
from pathlib import Path


def load_audio(file_path: str) -> str:
    """Accepts a WAV or MP3 audio file and returns the file path after validation."""
    supported_formats = {".wav", ".mp3", ".m4a", ".flac", ".ogg"}
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Audio file not found: {file_path}")
    if path.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported format: {path.suffix}. Supported: {supported_formats}"
        )

    return str(path)


if __name__ == "__main__":
    audio_path = load_audio(sys.argv[1])
    print(f"Audio file accepted: {audio_path}")
