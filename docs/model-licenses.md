# Third-Party Model License Notes

The repository's [MIT License](../LICENSE) covers only the original notes, data tables, tests, and scripts. It does not cover third-party models, weights, voice data, or dependencies. Those remain under their own licenses.

The table below records the license metadata displayed on Hugging Face for the listed model IDs while this copy was prepared (December 2026). It is a research aid, not legal advice. Licenses and model cards can change; always verify the upstream source before use, especially for commercial or voice-cloning use.

| Model | License metadata | Notes |
|---|---|---|
| `hexgrad/Kokoro-82M` | Apache-2.0 | Permissive; model card lists Apache-2.0. |
| `owensong/Inflect-Micro-v2` | Apache-2.0 | Original code and weights under Apache-2.0; bundled third-party components keep their own notices. |
| `k2-fsa/OmniVoice` | Code Apache-2.0; weights CC-BY-NC | The model card states the pre-trained model is CC-BY-NC (non-commercial) because of training data constraints. |
| `facebook/mms-tts-eng`, `facebook/mms-tts-hin` | CC-BY-NC-4.0 | Non-commercial. |
| `rhasspy/piper-voices` | MIT (repository) | Check the individual voice's model card and dataset terms for each voice. |
| `kakao-enterprise/vits-ljs` | MIT | Permissive. |
| `microsoft/speecht5_tts` | MIT | Check the separate HiFi-GAN vocoder and dataset terms as well. |
| `freyavoice/Freya-TTS` | Apache-2.0 | Metadata shown for the current upstream repository after a rename; verify the model card. |
| `suno/bark-small`, `suno/bark` | MIT | Permissive metadata; check the model card for use limitations. |
| `coqui/XTTS-v2` | Coqui Public Model License | Custom license; review the terms before use. |
| `OuteAI/OuteTTS-0.2-500M` | CC-BY-NC-4.0 | Non-commercial. |
| `facebook/fastspeech2-en-ljspeech` | Not declared in Hugging Face metadata | Check the upstream repository and LJSpeech dataset terms. |
| `Audio8/Audio8-TTS-Preview-0.6b`, `Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4` | Apache-2.0 | Metadata shown on the current upstream repository, which has moved or been renamed since the snapshot. |
| `Aratako/Irodori-TTS-v4-Small` | MIT | Permissive. |
| `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` | Apache-2.0 | Permissive metadata. |
| `nvidia/magpie_tts_multilingual_357m` | NVIDIA Open Model License | Custom NVIDIA terms; review the license. |
| `FunAudioLLM/Fun-CosyVoice3-0.5B-2512` | Apache-2.0 | Permissive metadata. |
| `ResembleAI/chatterbox` | MIT | Permissive metadata; check the model card for voice-cloning and responsible-use terms. |

## Additional attribution notes

- Model names, repository IDs, and publisher names are third-party trademarks or factual identifiers used for attribution and comparison only.
- This repository does not redistribute model weights, voice samples, or generated audio.
- Benchmark outputs and downloaded weights under `models/` are local-only and excluded from version control.
- Adapter dependencies (`torch`, `transformers`, `kokoro`, `piper-tts`, `omnivoice`, `outetts`, `freyatts`, `huggingface_hub`, and others) carry their own licenses and notices.
