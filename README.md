# Between Generations: A Table Without Phones

## Project Overview

**Between Generations: A Table Without Phones** is a 75-second AI-assisted short film about the relationship between technology, family traditions, and human connection.

The film reflects on growing up with limited access to technology, experiencing the rise of smartphones and artificial intelligence, and preserving meaningful family interactions.

Its central message is to embrace technology and AI responsibly without losing the values and relationships that make us human.

## Target Audience

- Teenagers and young adults who use smartphones, social media, and AI.
- Parents and educators interested in digital responsibility and family connection.

## Production Tools

| Tool | Purpose |
|---|---|
| Google Gemini / Nano Banana | AI-generated visual assets |
| Gemini Text-to-Speech | English and Amharic narration |
| ACE-Step | Original instrumental soundtrack |
| Faster-Whisper | Speech transcription and subtitle timing |
| Python | Production pipeline and automation |
| FFmpeg | Scene animation, editing, audio mixing, subtitles, and video export |

## Film Versions

The `outputs/` directory contains:

- `between_generations_english_complete.mp4` — English horizontal film.
- `between_generations_amharic_complete.mp4` — Amharic horizontal film with English subtitles.
- `between_generations_english_vertical.mp4` — English vertical film.
- `between_generations_amharic_vertical.mp4` — Amharic vertical film with English subtitles.

## Project Structure

```text
heritage-short/
├── assets/
│   ├── images/
│   ├── video/
│   └── audio/
├── logs/
├── outputs/
├── pipeline/
├── schema/
├── storyboard.json
├── DESIGN.md
├── ARCHITECTURE.md
├── EXPERIMENTS.md
├── FAILURES.md
├── COSTS.md
├── ETHICS.md
├── runs.jsonl
└── README.md
```

## Reproduction

### 1. Set up the environment

Create and activate a Python virtual environment, then install the required packages.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install jsonschema google-genai faster-whisper
```

FFmpeg must also be installed and available in the system PATH.

### 2. Validate the storyboard

```powershell
python pipeline/validate_storyboard.py
```

### 3. Generate narration

Configure the `GEMINI_API_KEY` environment variable, then run:

```powershell
python pipeline/generate_narration.py
```

### 4. Generate scenes

Generate the AI images and save them in `assets/images/` using the shot filenames referenced by the pipeline.

Then run:

```powershell
python pipeline/create_scene_clips.py
```

### 5. Assemble the films

```powershell
python pipeline/assemble_film.py
```

### 6. Create subtitles

```powershell
python pipeline/transcribe_narration.py
python pipeline/create_synced_subtitles.py
python pipeline/transcribe_amharic.py
python pipeline/create_amharic_subtitles.py
```

### 7. Export final formats

The final video exports were assembled and converted using FFmpeg. See the commands and output files in the project workflow.

## Technical Approach

The project uses `storyboard.json` as the central production contract. It defines the ten shots, narration, visual prompts, motion prompts, and music cues.

Each shot is rendered independently from its corresponding image, allowing individual scenes to be regenerated without recreating the entire film.

FFmpeg applies pan-and-zoom motion, combines scenes, mixes narration with the original score, and exports the final formats.

## AI Disclosure

AI tools were used to generate visual assets, narration, and music. The film includes an AI disclosure end card.

No real person's likeness or voice was intentionally imitated.

## Limitations

Full AI video generation was replaced with animated still images because of time and execution constraints. Amharic subtitle timing has a small mismatch.

See `FAILURES.md` for further details.
