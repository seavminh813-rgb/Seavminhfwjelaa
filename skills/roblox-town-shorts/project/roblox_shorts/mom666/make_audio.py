"""Horror sound bed in code: low drone that builds from START, a swell at SWELL, a deep hit at HIT, silence after END.
python make_audio.py out.wav --len 56 --start 23.5 --swell 46.2 --hit 54.45 --end 55.35
Then mix:  ffmpeg -i voice.wav -i music.wav -i out.wav -filter_complex "[0][1][2]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" mix.wav
"""
import argparse, numpy as np, soundfile as sf
from scipy.signal import butter, lfilter

a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--len", type=float, default=56)
a.add_argument("--start", type=float, default=23.5); a.add_argument("--swell", type=float, default=46.2)
a.add_argument("--hit", type=float, default=54.45); a.add_argument("--end", type=float, default=55.35)
o = a.parse_args()
sr = 44100; N = int(o.len * sr); t = np.arange(N) / sr; rng = np.random.default_rng(1)
env = np.clip((t - o.start) / 6, 0, 1) ** 1.5 * (t < o.end)
drone = (np.sin(2 * np.pi * 55 * t) + 0.7 * np.sin(2 * np.pi * 55.7 * t) + 0.4 * np.sin(2 * np.pi * 82.4 * t)) * 0.12
b, a2 = butter(2, 400 / (sr / 2)); n = lfilter(b, a2, rng.standard_normal(N)); n /= np.abs(n).max()
drone = (drone + 0.10 * n * (0.5 + 0.5 * np.sin(2 * np.pi * 0.25 * t))) * env
drone *= 1 + 0.6 * np.exp(-((t - o.swell) / 0.8) ** 2)
ts = t - o.hit; m = (ts >= 0) & (ts < 2.0); boom = np.zeros(N)
f = 60 * np.exp(-ts[m] * 1.2) + 25; ph = 2 * np.pi * np.cumsum(f) / sr
boom[m] = np.sin(ph) * np.exp(-ts[m] * 2.2) * 0.9 + rng.standard_normal(m.sum()) * np.exp(-ts[m] * 9) * 0.25
mix = drone + boom; k = t > o.end; mix[k] *= np.exp(-(t[k] - o.end) * 3)
mix *= 0.95 / max(1e-6, np.abs(mix).max())
sf.write(o.out, np.stack([mix, mix], 1).astype(np.float32), sr); print("ok", o.out)
