import numpy as np


def run(text, out_wav):
    from transformers import pipeline

    tts = pipeline("text-to-speech", model="facebook/mms-tts-eng")
    result = tts(text)
    waveform = np.array(result["audio"]).reshape(-1)
    sr = result["sampling_rate"]
    from scipy.io import wavfile

    wavfile.write(out_wav, sr, (np.clip(waveform, -1, 1) * 32767).astype(np.int16))
    return waveform, sr, {}
