# System Architecture

## Overview

The project uses a Python-based production pipeline with `storyboard.json` as its central source of truth.

The pipeline separates content planning, asset generation, audio production, scene rendering, and final video assembly.

## Production Workflow

1. **Story planning:** Define the film's story, audience, narration, and visual direction in `DESIGN.md`.
2. **Storyboard:** Store the ten shots, prompts, narration, and music cues in `storyboard.json`.
3. **Validation:** Use JSON Schema and Python to validate the storyboard.
4. **Visual generation:** Generate ten AI images using Gemini Nano Banana.
5. **Narration:** Generate English and Amharic audio using Gemini Text-to-Speech.
6. **Music:** Generate an original instrumental soundtrack using ACE-Step.
7. **Scene rendering:** Use FFmpeg to animate individual still images with pan-and-zoom motion.
8. **Audio processing:** Combine narration and music with sidechain compression for ducking.
9. **Subtitles:** Generate English subtitles using speech recognition timestamps and storyboard narration.
10. **Assembly:** Combine scenes, narration, music, and subtitles into final films.
11. **Export:** Produce horizontal 16:9 and vertical 9:16 versions.

## Main Components

| Component | Responsibility |
|---|---|
| `storyboard.json` | Central shot and content definition |
| `schema/storyboard.schema.json` | Storyboard validation rules |
| `pipeline/validate_storyboard.py` | Validates project data |
| `pipeline/generate_narration.py` | Generates narration |
| `pipeline/create_scene_clips.py` | Creates individual animated scenes |
| `pipeline/assemble_film.py` | Combines scenes, narration, music, and subtitles |
| `pipeline/create_radio_cut.py` | Creates narration and music audio tests |
| `pipeline/transcribe_narration.py` | Transcribes English narration |
| `pipeline/transcribe_amharic.py` | Transcribes Amharic narration |
| `pipeline/create_synced_subtitles.py` | Creates English subtitles |
| `pipeline/create_amharic_subtitles.py` | Creates English subtitles for Amharic narration |

## Selective Regeneration

Each storyboard shot is rendered independently into its own scene clip.

The scene-generation script supports two modes:

**Generate all scenes:**
```powershell
python pipeline/create_scene_clips.py
```

**Regenerate one specific shot:**
```powershell
python pipeline/create_scene_clips.py --shot 3
```

The `--shot` argument selects a single storyboard shot and updates only its corresponding scene clip. For example, regenerating Shot 3 updates `outputs/scenes/scene_03.mp4` without recreating the other nine clips.

This makes individual scene updates more efficient and supports reproducible production.

## Technology Stack

- Python
- JSON and JSON Schema
- Google Gemini
- ACE-Step
- Faster-Whisper
- FFmpeg

## Output

The pipeline produces two language versions in two aspect ratios, with an AI disclosure end card.
