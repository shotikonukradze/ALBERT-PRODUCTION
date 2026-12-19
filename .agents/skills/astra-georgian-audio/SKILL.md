---
name: astra-georgian-audio
description: Prepare local Georgian voice, typography, effects, score or cue alignment.
---

Albert’s permanent Georgian narrator is the creator. Use only the creator’s supplied recording for that episode. Preserve the take locally under 05_Audio/Albert. Never clone, synthesize, regenerate or upload the isolated voice. When a new take is unavailable, deliver a captioned music and effects cut with a timed script. Use bundled DejaVu, measure lines in pixels and break by phrase. Sync accents to physical contact and leave pauses. Duck music under recorded dialogue and check loudness and true peak on the mux.

Use STORYTELLING_STYLE.md for phrasing. Keep a breathing space at the main visual reveal. Check that the final question reads in one pass and no sign-off follows it. Preserve approved audio if timing still matches.

Use Episodes/001_v3_sync.json as the timing example. Audition the source and find pauses with local FFmpeg silencedetect. Map spoken start, spoken end, target onset and actual text. Place complete phrases on action cues. Keep samples in order. Use narration.process to insert silence between phrases and derive captions, music gain and dialogue from the same times. Use separate effects and score stems. Verify the aligned raw stem before processing. Listen through all joins and check the encoded mix near −16 LUFS with true peak below −1 dBTP. Read PRODUCTION_PIPELINE.md for the Saturn-specific caption repair.

For continuous narration, preserve the whole take in one placement. Reuse a local Georgian MFA word and phone alignment, keeping script order and checking boundaries by ear. Cache JSON once per take. Drive Speech.sample, caption groups and action cues from it. Follow Episodes/002 for the file formats. Verify unprocessed sample order and listen through the encoded ending.
