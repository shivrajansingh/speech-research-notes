import numpy as np


def run(text, out_wav):
    import torch
    from transformers import SpeechT5ForTextToSpeech, SpeechT5HifiGan, SpeechT5Processor

    processor = SpeechT5Processor.from_pretrained("microsoft/speecht5_tts")
    model = SpeechT5ForTextToSpeech.from_pretrained("microsoft/speecht5_tts")
    vocoder = SpeechT5HifiGan.from_pretrained("microsoft/speecht5_hifigan")
    model = model.eval()
    vocoder = vocoder.eval()
    inputs = processor(text=text, return_tensors="pt")
    speaker_embeddings = torch.zeros((1, 512))
    with torch.no_grad():
        speech = model.generate_speech(
            inputs["input_ids"],
            speaker_embeddings=speaker_embeddings,
            vocoder=vocoder,
        )
    waveform = speech.numpy()
    from scipy.io import wavfile

    sr = 16000
    wavfile.write(out_wav, sr, (np.clip(waveform, -1, 1) * 32767).astype(np.int16))
    return waveform, sr, {}
