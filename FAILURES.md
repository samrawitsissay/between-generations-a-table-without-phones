# Failures and Limitations

## AI Video Generation

The planned AI video generation workflow using Wan 2.2 was not completed. Due to time and execution constraints, the project used AI-generated still images with FFmpeg Ken Burns pan-and-zoom animation as an alternative.

This approach allowed the film to maintain visual continuity and meet the required duration.

## Speech Recognition

Automatic speech recognition was used to estimate subtitle timing for both language versions.

The Amharic transcription produced phonetic transliteration rather than reliable Amharic text. English subtitles were therefore created using the English narration from the storyboard and aligned approximately to the Amharic audio.

A small subtitle timing mismatch remains in the Amharic version.

## Video Formats

Both horizontal and vertical versions were generated using FFmpeg. The vertical versions use a blurred background to preserve the original wide composition without cropping important visual content.

## Lessons Learned

- Validate each production stage before moving to the next.
- Keep the storyboard as the central source of truth.
- Test audio and subtitle synchronization early.
- Keep fallback workflows available when external AI generation services are unavailable or impractical.
