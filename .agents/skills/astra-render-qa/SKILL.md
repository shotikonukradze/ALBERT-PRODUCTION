---
name: astra-render-qa
description: Render, resume or validate a WonderLoop vertical episode.
---

Test the GPU and frame cache on D. Preview the poses, framing and each transition before final. Reuse only matching receipts. Check mobile boundaries, contrast, physical continuity, exposure, distinct frames, audio alignment and clipping. Probe both streams and decode the full master. Record any exception in 13_Quality_Control.

Apply RETENTION_GUIDE.md and CINEMATIC_QUALITY_GUIDE.md. Check the opening muted, the evidence before the answer and the final pause. For a revision, inspect both sides of every reused interval for stale captions and discontinuities.

Run 08_Reusable_Tools/verify.py on the final MP4 to create the required mobile preview. Check the matching _Mobile_720p.json for full duration, successful decode and size below 15,000,000 bytes. Retry only mobile.py for a failed transcode. Never overwrite the master.

For voiced edits verify source sample continuity before processing, listen for swallowed consonants at joins, inspect captions at phrase changes and decode both deliveries. Check that dialogue clears effects and music. Confirm the parent hashes. Keep all voice media out of Git.
