"""Generate a minimal WAV file for smoke-testing the audio loader."""

import wave
from pathlib import Path

SAMPLE_RATE = 16000
DURATION_SEC = 1


def main() -> Path:
    out = Path(__file__).resolve().parent.parent / "samples" / "test_silence.wav"
    out.parent.mkdir(parents=True, exist_ok=True)

    n_frames = SAMPLE_RATE * DURATION_SEC
    with wave.open(str(out), "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(b"\x00\x00" * n_frames)

    print(f"Created: {out}")
    return out


if __name__ == "__main__":
    main()
