
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORYBOARD = ROOT / "storyboard.json"
IMAGE_DIR = ROOT / "assets" / "images"
OUTPUT_DIR = ROOT / "outputs" / "scenes"

FPS = 24
WIDTH = 1920
HEIGHT = 1080


def main():
    parser = argparse.ArgumentParser(
        description="Generate cinematic scene clips from storyboard images."
    )
    parser.add_argument(
        "--shot",
        type=int,
        help="Generate only this shot number. Omit to generate all shots."
    )
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(STORYBOARD, "r", encoding="utf-8") as file:
        storyboard = json.load(file)

    shots = storyboard["shots"]

    if args.shot is not None:
        if args.shot < 1 or args.shot > len(shots):
            print(f"ERROR: Shot must be between 1 and {len(shots)}.")
            sys.exit(1)

        selected_shots = [(args.shot, shots[args.shot - 1])]
        print(f"Regenerating only Shot {args.shot}...\n")
    else:
        selected_shots = list(enumerate(shots, start=1))
        print(f"Creating all {len(shots)} cinematic scene clips...\n")

    for index, shot in selected_shots:
        image_name = f"shot_{index:02d}_"
        matching_images = list(IMAGE_DIR.glob(image_name + "*.png"))

        if not matching_images:
            print(f"ERROR: Image not found for shot {index}")
            continue

        image_path = matching_images[0]
        duration = float(shot["duration_seconds"])
        frame_count = round(duration * FPS)
        output_path = OUTPUT_DIR / f"scene_{index:02d}.mp4"

        print(f"Creating Shot {index}: {image_path.name}")
        print(f"Duration: {duration} seconds")

        zoom_filter = (
            f"scale={WIDTH}:{HEIGHT}:"
            "force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT},"
            "zoompan="
            "z='min(zoom+0.0007,1.12)':"
            "x='iw/2-(iw/zoom/2)':"
            "y='ih/2-(ih/zoom/2)':"
            f"d={frame_count}:"
            f"s={WIDTH}x{HEIGHT}:"
            f"fps={FPS},"
            "format=yuv420p"
        )

        command = [
            "ffmpeg",
            "-y",
            "-loop", "1",
            "-i", str(image_path),
            "-vf", zoom_filter,
            "-frames:v", str(frame_count),
            "-an",
            "-c:v", "libx264",
            "-preset", "ultrafast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            str(output_path)
        ]

        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if result.returncode != 0:
            print(f"FAILED: Shot {index}")
            print(result.stderr[-2000:])
            sys.exit(result.returncode)

        print(f"SUCCESS: {output_path.name}\n")

    print("\nSCENE GENERATION COMPLETE")
    print(f"Output folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
