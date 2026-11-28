"""Original ambient composition for MediaWerstak. No samples or external music.

48-second D-major pad/mallet loop, composed procedurally; reproducible source.
Writes a WAV to the supplied path; compress with FFmpeg separately.
"""
import sys
import wave
from pathlib import Path
import numpy as np

RATE = 32000
SECONDS = 48
t = np.arange(RATE * SECONDS, dtype=np.float64) / RATE
stereo = np.zeros((len(t), 2), dtype=np.float64)

def frequency(midi):
    return 440 * 2 ** ((midi - 69) / 12)

# Dadd9, Bm7, Gmaj7, Asus2. Each pad blooms slowly into the next chord.
chords = [[50, 57, 61, 66, 76], [47, 54, 57, 62, 69],
          [43, 54, 59, 62, 69], [45, 52, 57, 59, 64]]
for n, chord in enumerate(chords):
    start = n * 12
    phase = (t - start) % SECONDS
    envelope = np.where(phase < 14, np.sin(np.pi * np.clip(phase / 14, 0, 1)) ** 2, 0)
    for k, note in enumerate(chord):
        hz = frequency(note)
        for channel in [0, 1]:
            detune = 1 + (channel * 2 - 1) * .0008
            tone = np.sin(2 * np.pi * hz * detune * t + k * .3)
            tone += .13 * np.sin(2 * np.pi * hz * 2 * detune * t + .4)
            stereo[:, channel] += tone * envelope * .022

# Sparse soft struck notes; space and long release, no percussion.
melody = [74, 78, 81, 76, 74, 69, 73, 78, 71, 74, 78, 81, 76, 73, 71, 69]
for n, note in enumerate(melody):
    onset = n * 3 + 1
    dt = t - onset
    attack = np.clip(dt / .03, 0, 1)
    env = np.where(dt >= 0, attack * np.exp(-np.maximum(dt, 0) / 1.5), 0)
    tone = np.sin(2 * np.pi * frequency(note) * t) + .12 * np.sin(2 * np.pi * frequency(note) * 2 * t)
    pan = .25 if n % 2 else .75
    stereo[:, 0] += tone * env * .045 * pan
    stereo[:, 1] += tone * env * .045 * (1 - pan)

# A short stereo echo, soft normalization, and click-free loop boundaries.
dry = stereo.copy()
for delay, gain in [(.375, .18), (.75, .10), (1.125, .05)]:
    shift = int(delay * RATE)
    stereo += np.roll(dry[:, ::-1], shift, axis=0) * gain
stereo *= .5 * np.minimum(t / .25, 1)[:, None] * np.minimum((SECONDS - t) / .5, 1)[:, None]
peak = float(np.max(np.abs(stereo)))
stereo *= .32 / peak
out = Path(sys.argv[1]); out.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(out), 'wb') as audio:
    audio.setnchannels(2); audio.setsampwidth(2); audio.setframerate(RATE)
    audio.writeframes((stereo * 32767).astype('<i2').tobytes())
print(f'Original ambient: {SECONDS}s, stereo {RATE}Hz, peak {np.max(np.abs(stereo)):.3f}')
