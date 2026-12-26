import os
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
REF_AUDIO = Path(
    os.environ.get(
        "OMNIVOICE_REF_AUDIO",
        ROOT / "models" / "inflect_micro_v2" / "inflect_micro_v2.wav",
    )
).resolve()
REF_TEXT = (
    "The quick brown fox jumps over the lazy dog. "
    "Welcome to text to speech research on Apple silicon."
)


def run(text, out_wav):
    import soundfile as sf
    import torch
    from omnivoice import OmniVoice

    model = OmniVoice.from_pretrained(
        "k2-fsa/OmniVoice",
        device_map="cpu",
        dtype=torch.float16,
    )
    audio = model.generate(
        text=text,
        ref_audio=str(REF_AUDIO),
        ref_text=REF_TEXT,
    )
    waveform = np.array(audio[0], dtype=np.float32)
    sf.write(out_wav, waveform, 24000)
    return waveform, 24000, {}
