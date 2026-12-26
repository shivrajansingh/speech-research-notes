import numpy as np


def run(text, out_wav):
    import torch
    from transformers import AutoTokenizer, VitsModel

    model = VitsModel.from_pretrained("kakao-enterprise/vits-ljs")
    tokenizer = AutoTokenizer.from_pretrained("kakao-enterprise/vits-ljs")
    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        output = model(**inputs)
    waveform = output.waveform[0].numpy()
    from scipy.io import wavfile

    wavfile.write(
        out_wav,
        model.config.sampling_rate,
        (np.clip(waveform, -1, 1) * 32767).astype(np.int16),
    )
    return waveform, model.config.sampling_rate, {}
