import os
import sys

import numpy as np

FREYATTS_SRC = os.environ.get("FREYATTS_SRC")
if FREYATTS_SRC:
    sys.path.insert(0, FREYATTS_SRC)


def _device():
    device = os.environ.get("TTS_DEVICE")
    if device:
        return device
    import torch

    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def run(text, out_wav):
    from freyatts import FreyaTTS

    tts = FreyaTTS.from_pretrained("freyavoice/Freya-TTS", device=_device())
    wav = tts.synthesize(text, steps=32)
    tts.save_wav(wav, out_wav)
    return np.array(wav, dtype=np.float32), tts.sample_rate, {}
