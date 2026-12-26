# Candidate Shortlist

The evaluation started from an 11-model shortlist, originally kept as a plain ranked recommendation list. This page preserves that ranking and adds the outcome of the benchmark. Repository sizes come from the Hugging Face metadata captured with the shortlist ([shortlist_candidates.json](../data/shortlist_candidates.json)) and are approximate. Model IDs and sizes are a 2026 snapshot; some upstream repositories may have changed since then.

## Original 11-model shortlist

| Rank | Model | Repository size | Outcome | Notes |
|---:|---|---:|---|---|
| 1 | `k2-fsa/OmniVoice` | 3.27 GB | Tested | Works on CPU in fp16; 600+ languages, voice cloning, and voice design; about 226 s for 5.9 s of audio and 1.4 GB peak RSS. MPS hung on the test machine. Weight license is non-commercial. |
| 2 | `Audio8/Audio8-TTS-Preview-0.6b` | 2.57 GB | Skipped | Above the roughly 1.5 GB screening limit; fp32 model. |
| 3 | `owensong/Inflect-Micro-v2` | 67 MB | Tested — fastest | 3.2 s for 6.3 s of audio, 647 MB peak RSS, 24 kHz, single built-in voice. |
| 4 | `Aratako/Irodori-TTS-v4-Small` | 3.08 GB | Skipped | Above the screening limit. |
| 5 | `Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4` | 1.02 GB | Skipped | Below the size limit, but judged too complex and likely too slow as an LLM-based runtime. |
| 6 | `hexgrad/Kokoro-82M` | 363 MB | Tested — best quality | 8.3 s for 6.8 s of audio, 977 MB peak RSS, 24 kHz. |
| 7 | `freyavoice/Freya-TTS` | 733 MB | Tested | Works, but took about 215 s for 6.8 s of audio; diffusion model; Turkish-only in the reviewed model card. |
| 8 | `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice` | 4.52 GB | Skipped | Above the screening limit. |
| 9 | `nvidia/magpie_tts_multilingual_357m` | 1.92 GB | Skipped | Above the screening limit. |
| 10 | `FunAudioLLM/Fun-CosyVoice3-0.5B-2512` | 9.75 GB | Skipped | Above the screening limit. |
| 11 | `ResembleAI/chatterbox` | 13.87 GB | Skipped | Above the screening limit. |

The shortlist was not the only source of candidates; four additional models from the curated list were also benchmarked.

## Other tested candidates

| Model | Repository size | Result |
|---|---:|---|
| `facebook/mms-tts-eng` | 291 MB | 4.4 s for 6.5 s of audio, 216 MB peak RSS, 16 kHz; lowest measured peak RSS in the test. |
| `rhasspy/piper-voices` (`en_US-hfc_female-medium`) | 63 MB voice | 262 MB peak RSS, 22.05 kHz, CPU-only ONNX; 20.8 s on the first run. |
| `kakao-enterprise/vits-ljs` | 291 MB | 7.3 s for 6.9 s of audio, 763 MB peak RSS, 22.05 kHz. |
| `microsoft/speecht5_tts` | 586 MB | 157.5 s for 4.4 s of audio, 640 MB peak RSS, 16 kHz; slow vocoder. |

## Skipped during benchmarking

- `OuteAI/OuteTTS-0.2-500M` (1.02 GB) — exceeded the timeout; runtime API churn.
- `facebook/fastspeech2-en-ljspeech` (551 MB) — skipped because of a broken model config and an incomplete adapter; no results.
- `coqui/XTTS-v2` (2.09 GB), `suno/bark-small` (1.69 GB), and `suno/bark` (22.2 GB) — above the memory/size screening limit.

See [benchmark-report.md](benchmark-report.md) for the full results, methodology, and recommendations.
