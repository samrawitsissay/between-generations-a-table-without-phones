
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "assets" / "audio"
OUTPUT = ROOT / "outputs"

OUTPUT.mkdir(exist_ok=True)


def create_radio_cut(narration_file, output_file):
    narration = AUDIO / narration_file
    music = AUDIO / "original_score.wav"
    output = OUTPUT / output_file

    # Read the actual narration duration.
    probe = subprocess.run(
        [
            "ffprobe", "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(narration)
        ],
        capture_output=True,
        text=True,
        check=True
    )

    duration = float(probe.stdout.strip())

    command = [
        "ffmpeg", "-y",
        "-f", "lavfi",
        "-i", f"color=c=black:s=1920x1080:r=25:d={duration}",
        "-i", str(narration),
        "-i", str(music),

"-filter_complex",
(
    "[1:a]asplit=2[narr_main][narr_side];"
    "[narr_main]volume=1.0[narr];"
    "[2:a]volume=0.45[music];"
    "[music][narr_side]"
    "sidechaincompress="
    "threshold=0.02:"
    "ratio=8:"
    "attack=20:"
    "release=1000"
    "[ducked];"
    "[narr][ducked]"
    "amix=inputs=2:duration=first:"
    "dropout_transition=2,"
    "alimiter=limit=0.95[audio]"
),

        "-map", "0:v",
        "-map", "[audio]",
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-c:a", "aac",
        "-b:a", "192k",
        "-t", str(duration),
        "-shortest",
        str(output)
    ]

    print(f"\nCreating {output_file}...")
    subprocess.run(command, check=True)

    print(f"Saved: {output}")
    print(f"Duration: {duration:.1f} seconds")


def main():
    create_radio_cut(
        "narration_english.wav",
        "radio_cut_english.mp4"
    )

    create_radio_cut(
        "narration_amharic.wav",
        "radio_cut_amharic.mp4"
    )

    print("\nBOTH RADIO CUTS CREATED SUCCESSFULLY")


if __name__ == "__main__":
    main()
