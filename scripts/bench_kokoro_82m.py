import numpy as np


def run(text, out_wav):
    from kokoro import KPipeline

    pipeline = KPipeline(lang_code="a")
    result = next(pipeline(text, voice="af_heart"))
    waveform = np.array(result.audio, dtype=np.float32)
    sr = 24000
    from scipy.io import wavfile

    wavfile.write(out_wav, sr, (np.clip(waveform, -1, 1) * 32767).astype(np.int16))
    return waveform, sr, {}
