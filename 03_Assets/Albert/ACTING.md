# Albert 2.0
Use the approved actor through acting.perform for new shots. Run from the studio root with 04_Animations and 03_Assets/Albert on sys.path. The previous actor stays available for Episode 01.

```python
from acting import perform, sequence, Speech
# Initialize once with the episode's cached phone alignment
speech = Speech(alignment)
def shot(batch, t, root, coin_position, camera_xyz):
    state = sequence(t, (0, 'curious'), (1.7, 'concentrated'), (2.4, 'happy'))
    state.update(point=0.76, tilt=0.2)
    return perform(batch, t, root, state, speech.sample(t), phase=min(1,t/2.4),
                   target=coin_position, camera=camera_xyz)
```

- The return value is the free palm in stage coordinates. Attach the object there and release into the scene's physical trajectory. Use seat, wind, reach, lift, finger and lean for secondary direction.
- Supply a fixed XYZ, 'camera' or a position function of time in the same coordinates as root. Callable targets lead head turns by 115 ms. Manual channels use yaw, pitch and tilt in radians, dx and dy between −1 and 1. Use a target weight or key the axes explicitly, avoiding double direction.
- acting_manifest.json lists all 50 names. Blend emotional weights over time. Gate nod, shake, throw, catch, react and recover with phase from 0 to 1. Use blink sparingly near a shift in attention. Speech.sample returns overlapping phoneme weights using the stored Georgian alignment. Pass None during an offscreen aside. Inspect closure and rounded vowels on the final picture.
- Run 03_Assets/Albert/test_acting.py with studio Python to test five renders per control and refresh ACTING_V2.png. Compare this sheet with the approved model before changing materials or geometry.
