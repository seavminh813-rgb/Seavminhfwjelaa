"""Speech to text with word-level timestamps (faster-whisper, runs locally, free).

  python transcribe.py VIDEO OUT_PREFIX [--model base|small|medium] [--lang en]

Writes OUT_PREFIX.json (segments + words with start/end) and OUT_PREFIX.srt.
Model guide: base = fast (default), small = better, medium = best but slow on CPU.
"""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(__file__))
from common import load_audio, save_json, fmt_ts

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("out")
ap.add_argument("--model", default="base"); ap.add_argument("--lang", default=None)
a = ap.parse_args()

from faster_whisper import WhisperModel
audio = load_audio(a.video)
model = WhisperModel(a.model, device="cpu", compute_type="int8")
segs, info = model.transcribe(audio, word_timestamps=True, language=a.lang, vad_filter=True)
out = {"language": info.language, "duration": info.duration, "segments": []}
for s in segs:
    out["segments"].append({"start": s.start, "end": s.end, "text": s.text.strip(),
                            "words": [{"w": w.word.strip(), "s": w.start, "e": w.end, "p": round(w.probability, 3)} for w in (s.words or [])]})
save_json(out, a.out + ".json")
with open(a.out + ".srt", "w", encoding="utf-8") as f:
    for i, s in enumerate(out["segments"], 1):
        f.write(f"{i}\n{fmt_ts(s['start'])} --> {fmt_ts(s['end'])}\n{s['text']}\n\n")
print(f"{len(out['segments'])} segments, language={info.language} -> {a.out}.json / .srt")
