"""Claude fills only new staging, gestures and cues. Verify opening at zero."""
import sys
sys.path.insert(1,'Episodes/'+'006')
from future import *
EP=Path('Episodes/006');TMP=Path('09_Cache/e06');PRE=Path('06_Previews/E06')
config=json.loads((EP/'episode.json').read_text('utf8'))
stage.tracks=night.tracks=tracks=json.loads((EP/'timing.json').read_text('utf8'))
# Write shot functions accepting seconds t. Use actor, cam, say, bl, ease, pulse and cached.
shots=[]  # ordered (start_seconds, function) pairs
high=[]   # Georgian words for emphasis
occlusions=()  # indices in shots
flashes=()
clips=[]  # optional short review ranges
if not shots or shots[0][0]!=0:raise ValueError('Block scenes.py against the aligned recording before rendering')
def grade(t):return .42

