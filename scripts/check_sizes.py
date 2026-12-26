"""Check sizes of curated well-known TTS models."""

import argparse
import json
import os
from pathlib import Path

from huggingface_hub import HfApi

DEFAULT_OUTPUT = (
    Path(__file__).resolve().parents[1] / "data" / "curated_candidates.json"
)

CANDIDATES = [
    "facebook/mms-tts-eng",
    "facebook/mms-tts-hin",
    "microsoft/speecht5_tts",
    "rhasspy/piper-voices",
    "hexgrad/Kokoro-82M",
    "kakao-enterprise/vits-ljs",
    "espnet/kan-bayashi_ljspeech_vits",
    "suno/bark-small",
    "suno/bark",
    "coqui/XTTS-v2",
    "OuteAI/OuteTTS-0.2-500M",
    "facebook/fastspeech2-en-ljspeech",
    "facebook/speecht5_tts",
    "myshell-ai/MeloTTS",
    "cvssp/vits-tts-libri",
    "lambdalabs/speech-mistral-7b",
    "facebook/vits-mms-eng",
    "Neuphonic/sherpa-onnx-kokoro-en-v0_19-int8",
    "rhasspy/kokoro-onnx",
    "pypi:kokoro",
    "DongyangKu/whisper-tts",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    api = HfApi(token=os.getenv("HF_TOKEN"))
    rows = []
    for model_id in CANDIDATES:
        try:
            info = api.model_info(model_id, files_metadata=True)
            sizes = [s.size for s in (info.siblings or []) if s.size]
            total = sum(sizes) if sizes else 0
            rows.append(
                {
                    "model": model_id,
                    "downloads": info.downloads,
                    "size_bytes": total,
                    "tags": [
                        tag
                        for tag in (info.tags or [])
                        if tag.startswith(("license", "pytorch", "onnx", "safetensors"))
                    ],
                }
            )
            print(f"{model_id:<45} {total / 1e6:9.1f} MB   dl={info.downloads}")
        except Exception as exc:  # noqa: BLE001
            print(f"{model_id:<45} ERROR: {exc}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
