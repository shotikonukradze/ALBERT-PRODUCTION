# Edit this cue section only in the generated sound.py.
cut=json.loads((Path(__file__).parent/'episode.json').read_text('utf8'))['cut_frame']/60
# Start with the original soft felt pad. Add motivated note, hinge, thump, tap, foot,
# noise, tick and toll events in seconds from timing.json. Review levels against speech.
for j,on in enumerate(np.arange(0,cut,4.2)):
 for key in [38,45,52]:note(on,key,.031,5.82,True)

