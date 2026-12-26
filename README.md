# Speech Research Notes

Notes, measurements, and small benchmark adapters from a 2026 text-to-speech (TTS) model evaluation on an Apple M2 laptop with 8 GB of unified memory. The goal was to find open models that run acceptably on a memory-constrained machine without a discrete GPU.

This is a research notebook, not a production TTS service or a packaged library.

## Key findings

- **Best quality pick: `hexgrad/Kokoro-82M`** — about 363 MB download, 24 kHz output, 8.3 s wall time for 6.8 s of audio, and about 977 MB peak RSS on the test machine.
- **Fastest pick: `owensong/Inflect-Micro-v2`** — about 67 MB download, 3.2 s wall time for 6.3 s of audio, about 647 MB peak RSS, and 24 kHz output.
- **Lowest measured memory: `facebook/mms-tts-eng`** — about 291 MB download, 216 MB peak RSS, 4.4 s for 6.5 s of audio, and 16 kHz output. The MMS family covers many languages with one model per language.
- **Smallest download / pure-CPU ONNX: Piper (`en_US-hfc_female-medium`)** — about 63 MB per voice, 262 MB peak RSS, 22.05 kHz output, and 20.8 s on the first run.
- **Feature pick: `k2-fsa/OmniVoice`** — 600+ languages plus voice cloning and voice design. It ran on CPU only in this test (MPS hung), took about 226 s for 5.9 s of audio, and its pre-trained weights are non-commercial.
- **Other tested models:** `kakao-enterprise/vits-ljs` performed well; `microsoft/speecht5_tts` works but has a very slow vocoder; `freyavoice/Freya-TTS` works but took about 215 s for 6.8 s of audio.
- **Skipped:** models above the roughly 1.5 GB screening limit were not downloaded, and a few smaller candidates were skipped because of runtime complexity, timeouts, or a broken config. The shortlist records all 11 original candidates and their outcomes.

## Recommendation

| Need | Model | Why |
|---|---|---|
| Best voice quality | `hexgrad/Kokoro-82M` | Best quality/speed balance in this test; Apache-2.0 |
| Fastest synthesis, tiny download | `owensong/Inflect-Micro-v2` | 67 MB, about 3 s for a sentence; Apache-2.0 |
| Lowest measured peak RSS | `facebook/mms-tts-eng` | 216 MB peak RSS; non-commercial CC-BY-NC-4.0 |
| Smallest download, simple ONNX CPU setup | Piper (`en_US-hfc_female-medium`) | 63 MB voice, CPU-only, MIT; one fixed voice per model |
| Many languages and voice cloning/design | `k2-fsa/OmniVoice` | Unmatched feature set, but about 37x realtime on CPU; non-commercial weights |
| Multilingual without cloning | `facebook/mms-tts-<lang>` | One lightweight model per language |

Avoid for this class of machine: SpeechT5 (slow vocoder), Freya-TTS (slow diffusion; Turkish-only in the reviewed model card), and models that load well above 1.5 GB.

Full tables, per-model numbers, and skipped-candidate reasons: [docs/benchmark-report.md](docs/benchmark-report.md).

## Repository contents

| Path | What it is |
|---|---|
| [docs/benchmark-report.md](docs/benchmark-report.md) | Full report: test system, methodology, results, recommendations, quick starts, and limitations |
| [docs/candidate-shortlist.md](docs/candidate-shortlist.md) | Ranked 11-model shortlist, plus other candidates and their outcomes |
| [docs/model-licenses.md](docs/model-licenses.md) | Third-party model license notes for the candidates |
| [data/shortlist_candidates.json](data/shortlist_candidates.json) | Hugging Face metadata for the 11 shortlisted models |
| [data/curated_candidates.json](data/curated_candidates.json) | Curated candidate list with download counts, size estimates, and tags |
| [data/model_candidates.json](data/model_candidates.json) | Raw search results from the Hugging Face model search |
| [scripts/hf_search.py](scripts/hf_search.py) | Re-run the Hugging Face search |
| [scripts/check_sizes.py](scripts/check_sizes.py) | Re-check repository sizes and tags for the curated candidates |
| [scripts/bench.py](scripts/bench.py) | Shared benchmark harness: wall time, peak RSS, WAV output, and JSON report |
| `scripts/bench_<model>.py` | Eight per-model adapters for the models that were actually benchmarked |
| [tests/test_repo.py](tests/test_repo.py) | Standard-library checks for data files, document links, and the benchmark harness |

Model weights under `models/`, generated WAV/JSON outputs, virtual environments, and `.env` files are not committed. They are covered by [.gitignore](.gitignore).

## How to use

### Read the notes

Start with the [benchmark report](docs/benchmark-report.md), then the [shortlist](docs/candidate-shortlist.md) and [model license notes](docs/model-licenses.md). Model names, sizes, and timings are a 2026 snapshot; Hugging Face model IDs, publishers, licenses, and sizes can change.

### Run the benchmark harness

Requires Python 3.9+ (verified with Python 3.12).

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/bench.py --help
```

On Windows PowerShell, activate the environment with `.venv\Scripts\Activate.ps1`.

`requirements.txt` installs only the shared tooling (`psutil`, `huggingface_hub`). Each adapter imports its model runtime lazily. Install the packages needed by the adapter you want to run:

| Adapter (`--model`) | Model | Extra packages / setup |
|---|---|---|
| `kokoro_82m` | `hexgrad/Kokoro-82M` | `kokoro`, `numpy`, `scipy` |
| `inflect_micro_v2` | `owensong/Inflect-Micro-v2` | `numpy`, `scipy`, plus the model repo's own dependencies; download it into `models/inflect_micro_v2/` with `hf download owensong/Inflect-Micro-v2 --local-dir models/inflect_micro_v2` |
| `mms_tts_eng` | `facebook/mms-tts-eng` | `torch`, `transformers`, `scipy`, `numpy` |
| `piper` | `rhasspy/piper-voices` (`en_US-hfc_female-medium`) | `piper-tts`, `numpy`, `huggingface_hub` |
| `vits_ljs` | `kakao-enterprise/vits-ljs` | `torch`, `transformers`, `scipy`, `numpy` |
| `speecht5_tts` | `microsoft/speecht5_tts` and `microsoft/speecht5_hifigan` | `torch`, `transformers`, `scipy`, `numpy` |
| `omnivoice` | `k2-fsa/OmniVoice` | `omnivoice`, `torch`, `numpy`, `soundfile`; needs a reference WAV at `models/inflect_micro_v2/inflect_micro_v2.wav` or the `OMNIVOICE_REF_AUDIO` environment variable |
| `freya_tts` | `freyavoice/Freya-TTS` | `freyatts`, `torch`, `numpy`; optionally set `FREYATTS_SRC` for a local checkout and `TTS_DEVICE=mps`, `cuda`, or `cpu` |

Example runs from the repository root:

```bash
python scripts/bench.py --model kokoro_82m
python scripts/bench.py --model inflect_micro_v2
python scripts/bench.py --model omnivoice --out models
```

Outputs are written to `models/<model>.wav` and `models/<model>.report.json` by default; use `--out` to change the directory. The harness runs one model per process so peak-RSS readings are not mixed with other models. Package versions were not pinned in this notes repository; use versions compatible with each upstream model card, and expect API drift over time.

Optional: set the `HF_TOKEN` environment variable for gated models or higher Hugging Face API limits. Never commit tokens or `.env` files.

### Refresh the candidate data

```bash
pip install huggingface_hub
python scripts/hf_search.py --limit 30
python scripts/check_sizes.py
```

### Verify the repository

```bash
python -m unittest discover -s tests -v
```

## Method and limitations

- **Hardware:** MacBook Pro 14-inch (Apple Silicon), Apple M2 (8-core CPU), 8 GB unified memory, macOS 15.6.1. Python 3.9.6 and 3.12.13 were used for different model environments. Results are specific to this memory-constrained CPU/MPS setup.
- **Sample:** One fixed English sentence per model. Wall time includes model loading and, on first runs, model download.
- **Metrics:** Wall-clock seconds, audio duration, sample rate, and process peak RSS. Voice quality was judged informally by listening, not with MOS scores or a listener panel.
- **Selection bias:** Candidates were screened from Hugging Face by size and popularity; anything over about 1.5 GB was skipped outright. A skipped model may perform well on a machine with more memory.
- **Snapshot:** Timings, sizes, download counts, licenses, and model IDs reflect the 2026 research snapshot. Some upstream repositories have been renamed, moved, or updated since then. Re-run before making deployment decisions.

## References and attribution

All model names, repositories, and metadata belong to their respective authors and publishers. This repository compares third-party models and does not redistribute model weights, voice data, or generated audio. The primary sources are the Hugging Face model pages for the IDs listed in [docs/candidate-shortlist.md](docs/candidate-shortlist.md) and the API snapshots under [data/](data/). Adapter packages and helper projects are noted in the table above.

Model IDs, license names, and publisher names are third-party factual references kept for attribution. Hardware and runtime names (Apple, macOS, Hugging Face, PyTorch, and others) are likewise factual references to the tools used in the experiments.

## License

The original notes, data tables, and scripts in this repository are released under the [MIT License](LICENSE). This does not cover third-party models, model weights, voice data, or package dependencies, which remain under their own upstream licenses. See [docs/model-licenses.md](docs/model-licenses.md) for details and always verify the upstream model card before use.
