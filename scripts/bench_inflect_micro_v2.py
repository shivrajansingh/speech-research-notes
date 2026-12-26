import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = Path(
    os.environ.get("INFLECT_MODEL_DIR", ROOT / "models" / "inflect_micro_v2")
).resolve()
sys.path.insert(0, str(MODEL_DIR))


def run(text, out_wav):
    from inference import InflectTTS

    tts = InflectTTS(str(MODEL_DIR), device="cpu")
    sr, waveform = tts.synthesize(text)
    from scipy.io import wavfile

    wavfile.write(out_wav, sr, (np.clip(waveform, -1, 1) * 32767).astype(np.int16))
    return waveform, sr, {}
