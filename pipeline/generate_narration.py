
import json
import os
import base64
import time

from pathlib import Path
from datetime import datetime, timezone
from google import genai


ROOT = Path(__file__).resolve().parent.parent

STORYBOARD = ROOT / "storyboard.json"
AUDIO_DIR = ROOT / "assets" / "audio"
RUNS_FILE = ROOT / "runs.jsonl"

MODEL = "gemini-3.8-flash-tts"
VOICE = "Kore"


def load_storyboard():
    with open(STORYBOARD, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_audio(client, text, language, output_file):

    print(f"\nGenerating {language} narration...")

    start = time.perf_counter()

    interaction = client.interactions.create(
        model=MODEL,
        input=[
            {
                "type": "user_input",
                "content": [
                    {
                        "type": "text",
                        "text": text,
                        "annotations": [
                            {
                                "type": "speech_metadata",
                                "style": (
                                    "Warm, emotional, natural "
                                    "cinematic storytelling. "
                                    "Speak clearly at a moderate pace."
                                )
                            }
                        ]
                    }
                ]
            }
        ],
        response_format={"type": "audio"},
        generation_config={
            "speech_config": [
                {"voice": VOICE}
            ]
        }
    )

    if not interaction.output_audio or not interaction.output_audio.data:
        raise RuntimeError(f"No audio returned for {language}.")

    audio_data = base64.b64decode(interaction.output_audio.data)

    output_path = AUDIO_DIR / output_file
    output_path.write_bytes(audio_data)

    latency = round(time.perf_counter() - start, 2)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "operation": "text_to_speech",
        "model": MODEL,
        "language": language,
        "voice": VOICE,
        "latency_seconds": latency,
        "cost_usd": None,
        "output": str(output_path.relative_to(ROOT))
    }

    with open(RUNS_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False) + "\n")

    print(f"Saved: {output_path}")
    print(f"Generation time: {latency} seconds")


def main():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not found.")

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)

    storyboard = load_storyboard()

    english_text = " ".join(
        shot["narration_en"] for shot in storyboard["shots"]
    )

    amharic_text = " ".join(
        shot["narration_am"] for shot in storyboard["shots"]
    )

    client = genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta"}
    )

    generate_audio(
        client,
        english_text,
        "English",
        "narration_english.wav"
    )

    generate_audio(
        client,
        amharic_text,
        "Amharic",
        "narration_amharic.wav"
    )

    print("\nNARRATION GENERATION COMPLETED")


if __name__ == "__main__":
    main()
