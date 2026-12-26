import numpy as np

PIPER_REPO = "rhasspy/piper-voices"
VOICE_PREFIX = "en/en_US/hfc_female/medium/en_US-hfc_female-medium"


def run(text, out_wav):
    import wave

    from huggingface_hub import hf_hub_download
    from piper import PiperVoice

    model_path = hf_hub_download(PIPER_REPO, f"{VOICE_PREFIX}.onnx")
    config_path = hf_hub_download(PIPER_REPO, f"{VOICE_PREFIX}.onnx.json")
    voice = PiperVoice.load(model_path, config_path)
    with wave.open(out_wav, "wb") as w:
        voice.synthesize_wav(text, w)
    with wave.open(out_wav, "rb") as w:
        sr = w.getframerate()
        raw = w.readframes(w.getnframes())
    waveform = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32767.0
    return waveform, sr, {}
