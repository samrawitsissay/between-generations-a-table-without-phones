
import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

TRANSCRIPTION = ROOT / "outputs" / "english_transcription.json"
OUTPUT = ROOT / "outputs" / "subtitles_english_synced.srt"


def timestamp(seconds):
    milliseconds = round(seconds * 1000)
    hours, remainder = divmod(milliseconds, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    seconds, milliseconds = divmod(remainder, 1000)

    return (
        f"{hours:02}:{minutes:02}:"
        f"{seconds:02},{milliseconds:03}"
    )


def main():
    with open(TRANSCRIPTION, "r", encoding="utf-8") as file:
        segments = json.load(file)

    entries = []

    for index, segment in enumerate(segments, start=1):
        text = segment["text"].strip()

        # Correct a speech-recognition error using the intended wording.
        text = text.replace(
            "the same technology that help press can distract",
            "the same technology that helps us can distract"
        )

        lines = textwrap.wrap(text, width=48)

        entries.append(
            f"{index}\n"
            f"{timestamp(segment['start'])} --> "
            f"{timestamp(segment['end'])}\n"
            f"{chr(10).join(lines)}"
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT, "w", encoding="utf-8-sig") as file:
        file.write("\n\n".join(entries) + "\n")

    print("SYNCHRONIZED SUBTITLES CREATED")
    print(f"Subtitle entries: {len(entries)}")
    print(f"Saved to: {OUTPUT}")


if __name__ == "__main__":
    main()
