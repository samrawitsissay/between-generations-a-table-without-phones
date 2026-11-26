
import json
from pathlib import Path
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "assets" / "audio" / "narration_english.wav"
OUTPUT = ROOT / "outputs" / "english_transcription.json"

def main():
    print("Loading speech recognition model...")

    model = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8",
    cpu_threads=2,
    num_workers=1
)

    print("Analyzing English narration...")

    segments, info = model.transcribe(
        str(AUDIO),
        language="en",
        word_timestamps=True,
        vad_filter=True
    )

    results = []

    for segment in segments:
        item = {
            "start": round(segment.start, 3),
            "end": round(segment.end, 3),
            "text": segment.text.strip(),
            "words": []
        }

        if segment.words:
            for word in segment.words:
                item["words"].append({
                    "start": round(word.start, 3),
                    "end": round(word.end, 3),
                    "word": word.word.strip()
                })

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
