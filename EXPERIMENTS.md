# Experiments and Production Decisions

## Experiment 1: AI Image Generation

**Tool:** Google Gemini Nano Banana

**Objective:** Generate consistent cinematic visuals for the ten storyboard shots.

**Result:** Ten AI-generated images were created and saved in `assets/images/`.

**Decision:** Use the generated images as the visual foundation for the film.

## Experiment 2: AI Narration

**Tool:** Gemini Text-to-Speech

**Objective:** Generate narration in English and Amharic.

**Result:** Both narration audio files were generated successfully.

**Decision:** Use separate language versions to preserve accessibility for both audiences.

## Experiment 3: Original Music

**Tool:** ACE-Step

**Objective:** Generate an instrumental soundtrack with Ethiopian-inspired musical elements.

**Result:** An original instrumental soundtrack was created.

**Decision:** Use the soundtrack with reduced volume under narration.

## Experiment 4: Scene Animation

**Tool:** FFmpeg

**Objective:** Add movement to still images.

**Result:** Ten individual scene clips were generated using pan-and-zoom effects.

**Decision:** Use this approach as an alternative to full AI video generation.

## Experiment 5: Audio Ducking

**Tool:** FFmpeg sidechain compression

**Objective:** Reduce background music volume when narration is playing.

**Result:** Music and narration were combined successfully in the final films.

**Decision:** Keep narration clear and music in the background.

## Experiment 6: Subtitle Generation

**Tool:** Faster-Whisper and Python

**Objective:** Generate English subtitles synchronized with the narration.

**Result:** English subtitles were generated for both language versions. A small timing mismatch remains in the Amharic version.

**Decision:** Retain the generated subtitles and document the limitation.

## Experiment 7: Aspect Ratio Conversion

**Tool:** FFmpeg

**Objective:** Export horizontal and vertical versions.

**Result:** Four final videos were successfully created, each 75 seconds long.

**Decision:** Use blurred background filling for vertical exports to preserve the original composition.
