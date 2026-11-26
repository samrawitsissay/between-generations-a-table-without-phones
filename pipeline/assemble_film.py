
import json
import subprocess
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SCENE_DIR = ROOT / "outputs" / "scenes"
AUDIO_DIR = ROOT / "assets" / "audio"
OUTPUT_DIR = ROOT / "outputs"
STORYBOARD = ROOT / "storyboard.json"

FPS = 24

with open(STORYBOARD, "r", encoding="utf-8") as f:
    storyboard = json.load(f)

shots = storyboard["shots"]
total_duration = sum(float(s["duration_seconds"]) for s in shots)

OUTPUT_DIR.mkdir(exist_ok=True)

# --------------------------------------------------
# 1. Join the 10 visual scenes
# --------------------------------------------------

concat_file = OUTPUT_DIR / "scene_list.txt"

with open(concat_file, "w", encoding="utf-8") as f:
    for i in range(1, len(shots) + 1):
        scene = SCENE_DIR / f"scene_{i:02d}.mp4"
        if not scene.exists():
            raise FileNotFoundError(f"Missing scene: {scene}")

        path = str(scene.resolve()).replace("\\", "/")
        f.write(f"file '{path}'\n")

joined_video = OUTPUT_DIR / "joined_scenes.mp4"

print("Joining visual scenes...")

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", str(concat_file),
    "-c", "copy",
    str(joined_video)
], check=True)

print("Visual scenes joined successfully.")

# --------------------------------------------------
# 2. Create English subtitle file
# --------------------------------------------------

def timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    milliseconds = int(round((seconds - int(seconds)) * 1000))

    if milliseconds == 1000:
        secs += 1
        milliseconds = 0

    return (
        f"{hours:02}:{minutes:02}:"
        f"{secs:02},{milliseconds:03}"
    )


subtitle_file = OUTPUT_DIR / "subtitles_english.srt"

current_time = 0
subtitle_entries = []

for index, shot in enumerate(shots, start=1):
    duration = float(shot["duration_seconds"])
    narration = shot["narration_en"].strip()

    lines = textwrap.wrap(narration, width=55)

    subtitle_entries.append(
        f"{index}\n"
        f"{timestamp(current_time)} --> "
        f"{timestamp(current_time + duration)}\n"
        f"{chr(10).join(lines)}\n"
    )

    current_time += duration

with open(subtitle_file, "w", encoding="utf-8-sig") as f:
    f.write("\n".join(subtitle_entries))

print("English subtitles created.")

# --------------------------------------------------
# 3. Assemble each language version
# --------------------------------------------------

music = AUDIO_DIR / "original_score.wav"

versions = {
    "english": AUDIO_DIR / "narration_english.wav",
    "amharic": AUDIO_DIR / "narration_amharic.wav",
}

for language, narration in versions.items():

    if not narration.exists():
        raise FileNotFoundError(narration)

    output = OUTPUT_DIR / f"between_generations_{language}.mp4"

    print(f"\nCreating {language} version...")

    filter_graph = (
        f"[1:a]apad,atrim=duration={total_duration},"
        "asplit=2[voice][side];"
        f"[2:a]volume=0.35,atrim=duration={total_duration}[music];"
        "[music][side]sidechaincompress="
        "threshold=0.02:ratio=8:attack=20:release=1000[ducked];"
        "[voice][ducked]amix=inputs=2:duration=longest:"
        "dropout_transition=2,alimiter=limit=0.95[audio]"
    )

    command = [
        "ffmpeg", "-y",
        "-i", str(joined_video),
        "-i", str(narration),
        "-i", str(music),
        "-i", str(subtitle_file),
        "-filter_complex", filter_graph,
        "-map", "0:v:0",
        "-map", "[audio]",
        "-map", "3:s:0",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-c:s", "mov_text",
        "-t", str(total_duration),
        "-metadata", "title=Between Generations: A Table Without Phones",
        "-metadata", f"language={language}",
        "-movflags", "+faststart",
        str(output)
    ]

    subprocess.run(command, check=True)

    print(f"SUCCESS: {output.name}")

print("\nFILM ASSEMBLY COMPLETE")
print(f"Duration: {total_duration} seconds")
print(f"Output folder: {OUTPUT_DIR}")
