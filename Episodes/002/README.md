# Why don't we feel Earth spinning?
The 60 s edit uses a single, continuous Georgian recording. script.txt is locked. episode.json and KA.srt have 34 caption groups. alignment.json is the word and phone clock.

| Seconds | Action and evidence |
|---|---|
| 0–11.50 | Albert addresses the camera on a terrace. Climb through cloud into the equatorial speed reveal. |
| 11.50–17.62 | Gold track lines replace the equator. Pass the train window, turn from scenery to viewer and bring up the coin. |
| 17.62–26.05 | Retimed 0.78 s arc to the same hand at 22.72. Parallel arrows show shared velocity. Match the coin rim to Earth. |
| 26.05–41.28 | Shared rotation, inward acceleration and a return to the carriage. Braking starts at 38.22. |
| 41.28–49.23 | The scale compares apparent weight relative to the pole. The mass stays fixed. |
| 49.23–60 | The speculative stop takes 51.52–52.52. Continue inertial motion, move in close for the question and hold in silence. |

## Production
stage.py extends the existing mesh batch, caption compositor and video writer. sets.py holds instanced 3D scenery. story.py blocks the camera, handoffs and acting. world.frag shades the globe and valley. materials.glsl and finish.frag control material response, focus, transitions and grading. Use 08_Reusable_Tools/cinematic.py for curve, camera, street_ascent, atmosphere, rail_match, window_pass, disc_match, instrument, coin_flight and brake.

Reuse the finished timing. align.py and timing.py are archival preparation scripts for the local Georgian MFA model. They require the original alignment workspace. For new takes first set fresh script boundaries, run local MFA in JSON mode on the prepared clips and verify correspondence before extracting timing. See RESEARCH.md for texture provenance and physical assumptions.

Run build.py sheet followed by times in seconds to review a contact sheet. Use build.py clips then cuts.py to decode the transition tests. Run audio.py and build.py master with studio Python from the root, then verify.py as documented in RESUME.md. Reuse all compatible cached segments. Use mobile.py alone when only the phone version is missing.
