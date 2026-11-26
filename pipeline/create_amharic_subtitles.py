
import json
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRANSCRIPTION = ROOT / "outputs" / "amharic_transcription.json"
STORYBOARD = ROOT / "storyboard.json"
OUTPUT = ROOT / "outputs" / "subtitles_amharic_english.srt"

# Each pair identifies the first and last transcription segments
# belonging to one storyboard shot. The end index is exclusive.
SEGMENT_GROUPS = [
    (0, 1),
    (1, 3),
    (3, 5),
    (5, 7),
    (7, 10),
    (10, 11),
    (11, 12),
    (12, 14),
    (14, 16),
    (16, 22),
]

def timestamp(seconds):
    milliseconds = round(seconds * 1000)
    hours, remainder = divmod(milliseconds, 3600000)
    minutes, remainder = divmod(remainder, 60000)
    seconds, milliseconds = divmod(remainder, 1000)

    return (
        f"{hours:02}:{minutes:02}:"
        f"{seconds:02},{milliseconds:03}"
    )

def main():
    with open(TRANSCRIPTION, "r", encoding="utf-8") as file:
        segments = json.load(file)

    with open(STORYBOARD, "r", encoding="utf-8") as file:
        storyboard = json.load(file)

    shots = storyboard["shots"]

    if len(shots) != len(SEGMENT_GROUPS):
        raise ValueError("The number of shots does not match the subtitle groups.")

    entries = []

    for index, shot in enumerate(shots):
        start_index, end_index = SEGMENT_GROUPS[index]
        group = segments[start_index:end_index]

        if not group:
            raise ValueError(f"No transcription segments for shot {index + 1}")

        start = group[0]["start"]
        end = group[-1]["end"]
        sentence = shot["narration_en"].strip()

        lines = textwrap.wrap(sentence, width=48)

        entries.append(
            f"{index + 1}\n"
            f"{timestamp(start)} --> {timestamp(end)}\n"
            f"{chr(10).join(lines)}"
        )

    with open(OUTPUT, "w", encoding="utf-8-sig") as file:
        file.write("\n\n".join(entries) + "\n")

    print("AMHARIC FILM ENGLISH SUBTITLES CREATED")
    print(f"Subtitle entries: {len(entries)}")
    print(f"Saved to: {OUTPUT}")

if __name__ == "__main__":
    main()
