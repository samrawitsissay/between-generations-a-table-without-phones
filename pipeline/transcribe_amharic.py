
import json
from pathlib import Path
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "assets" / "audio" / "narration_amharic.wav"
OUTPUT = ROOT / "outputs" / "amharic_transcription.json"


def main():
    print("Loading speech recognition model...")

    model = WhisperModel(
        "tiny",
        device="cpu",
        compute_type="int8",
        cpu_threads=2,
        num_workers=1
    )

    print("Analyzing Amharic narration...")

    segments, info = model.transcribe(
        str(AUDIO),
        language="am",
        vad_filter=True
    )

    results = []

    for segment in segments:
        item = {
            "start": round(segment.start, 3),
            "end": round(segment.end, 3),
            "text": segment.text.strip()
        }

        results.append(item)

        print(
            f"{item['start']:.2f}s - "
            f"{item['end']:.2f}s: {item['text']}"
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT, "w", encoding="utf-8") as file:
        json.dump(results, file, ensure_ascii=False, indent=2)

    print(f"\nTranscription saved: {OUTPUT}")
    print(f"Detected language: {info.language}")
    print(f"Segments: {len(results)}")


if __name__ == "__main__":
    main()

