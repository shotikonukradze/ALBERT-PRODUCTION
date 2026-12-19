# Three-input episode template

Use ALBERT.cmd new from the studio root. Do not edit the frozen episodes. production.py derives local entry points from Episodes/006 and this directory. New jobs retain the imported actors, shared scene graph, transitions, caption measurement, synthesis helpers, ducking, render cache, mux and verifier.

The user supplies script, recorded narration and direction files. Claude prepares phrases.txt from the recording. Use one line per speech region in this form.

```text
0.00 1.72 შეშინებული უკან შევტრიალდი.
2.47 3.43 კართან ნიკა იდგა.
4.12 6.79 რვეული სწრაფად დავხურე, | მაგრამ მან მაინც შეამჩნია.
```

These lines demonstrate the existing Part 3 timing only. The first two numbers are absolute onset and offset in seconds. Use the supplied text, including punctuation. A spaced vertical bar divides caption groups. Write numbers as spoken in Georgian in the approved transcript. MFA tokenization expects Georgian letters. Repair a mismatch with the actual take before alignment. Never replace the voice.

Once aligned, use timing.json for speech, camera and action cues. In the generated scenes.py take t in absolute seconds. Reuse actor, head, mom, cam, tr, cached and the established sets. Stage a shot as a function, add its start time to shots and align high with the words to highlight. Set occlusions or flashes only for motivated transitions. Grade with finish and a single vignette. The default preview samples each shot at its midpoint. Pick important between-shot instants in look.py when needed.

soundtrack.py is spliced into sound.py. Place score and effect triggers there before the mix section. The helper names note, foot, tap, thump, hinge, noise, chirp, tick and toll use recording time. Use say(t, onset, offset) only for visible dialogue. Never modify archived global timing files.

The launcher uses the transcript hash and decoded audio hash to avoid repeat alignment. Keep direction notes and generated source free of personal information. Review changes before staging.

