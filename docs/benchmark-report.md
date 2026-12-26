# Speech Research Notes — TTS Benchmark Report (Apple M2, 8 GB)

This report summarizes a 2026 evaluation of open text-to-speech models that could realistically run on a laptop with 8 GB of unified memory. It is a research snapshot, not a leaderboard. Model IDs, sizes, licenses, and timings can change upstream.

## 1. Test system

| Component | Value |
|---|---|
| Machine | MacBook Pro 14-inch (Apple Silicon) |
| Chip | Apple M2, 8-core CPU, Metal 3 |
| Memory | 8 GB unified (CPU/GPU shared) |
| OS | macOS 15.6.1 |
| Python | 3.9.6 (system) and 3.12.13 (for Kokoro) |

Key constraint: 8 GB unified RAM means peak process RSS should stay under about 3.5 GB to avoid heavy swap.

## 2. Methodology

- Candidates were screened from Hugging Face by repository size and downloads; anything over about 1.5 GB was skipped outright.
- Each model ran in an isolated virtual environment (`venv/` for Python 3.9, `venv312/` for Python 3.12) on a fixed English sample sentence. Those environments and the downloaded weights are not committed.
- Measured: wall time (including model load and any first-run download), peak RSS, output duration, and sample rate. One WAV per model was saved for listening.
- PyTorch used MPS (Metal) where supported. OmniVoice was run on CPU because MPS hung.

## 3. Results — tested models (best to worst)

| # | Model | Size | Wall time* | Peak RSS | Audio | Verdict |
|---:|---|---:|---:|---:|---:|---|
| 1 | `owensong/Inflect-Micro-v2` | 67 MB | 3.2 s for 6.3 s | 647 MB | 24 kHz | Excellent — fastest, tiny |
| 2 | `facebook/mms-tts-eng` | 291 MB | 4.4 s for 6.5 s | 216 MB | 16 kHz | Excellent — lowest measured RSS |
| 3 | `hexgrad/Kokoro-82M` | 363 MB | 8.3 s for 6.8 s | 977 MB | 24 kHz | Recommended — best quality |
| 4 | `kakao-enterprise/vits-ljs` | 291 MB | 7.3 s for 6.9 s | 763 MB | 22.05 kHz | Good |
| 5 | Piper ONNX (`en_US-hfc_female-medium`) | 63 MB voice | 20.8 s (first run) | 262 MB | 22.05 kHz | Good — CPU-only, smallest download |
| 6 | `k2-fsa/OmniVoice` (fp16) | 3.3 GB download / 1.6 GB loaded | 226.3 s for 5.9 s | 1.4 GB | 24 kHz | Usable — 600+ languages and voice cloning; CPU-only (MPS hangs); RTF about 37x |
| 7 | `microsoft/speecht5_tts` | 586 MB | 157.5 s for 4.4 s | 640 MB | 16 kHz | Usable — very slow vocoder |
| 8 | `freyavoice/Freya-TTS` | 733 MB | 214.7 s for 6.8 s | 324 MB | 48 kHz | Works — very slow diffusion; Turkish-only in the reviewed model card |

\* Wall time includes a one-time model download on first run; subsequent runs are similar because the download is a small fraction of total time.

Peak RSS and timing figures are the values recorded during the original experiments. They are approximate, depend on the runtime versions and machine state, and should be re-measured for your own environment.

### Skipped or not benchmarked

| # | Model | Size | Reason |
|---:|---|---:|---|
| 9 | `facebook/fastspeech2-en-ljspeech` | 551 MB | Skipped — broken model config and incomplete adapter; no results |
| 10 | `OuteAI/OuteTTS-0.2-500M` | 1.02 GB | Skipped — exceeded the timeout; runtime API churn |
| 11 | `Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4` | 1.02 GB | Skipped — LLM-based runtime, complex setup, judged likely slow |
| 12 | `coqui/XTTS-v2` | 2.09 GB | Skipped — too large for an 8 GB machine |
| 13 | `suno/bark-small` | 1.69 GB | Skipped — too large |
| 14 | `suno/bark` | 22.2 GB | Skipped — far too large |

The 11-model shortlist and the dispositions for every shortlisted candidate are in [candidate-shortlist.md](candidate-shortlist.md). Adapters are included only for the eight models that were successfully benchmarked.

## 4. Recommendation

**Tier 1 — best quality:** `hexgrad/Kokoro-82M` (363 MB, 8.3 s, about 977 MB peak RSS, 24 kHz, Apache-2.0). It had the best voice quality in this test while still fitting comfortably on the machine.

**Tier 1 — fastest and smallest download:** `owensong/Inflect-Micro-v2` (67 MB, 3.2 s, about 647 MB peak RSS, 24 kHz, Apache-2.0). Solid quality with a single built-in English voice.

**Tier 1 — lowest measured memory:** `facebook/mms-tts-eng` (291 MB download, 216 MB peak RSS, 4.4 s for 6.5 s of audio, 16 kHz, CC-BY-NC-4.0). This is the lightest model by measured peak RSS, but its license is non-commercial.

**Tier 2 — unmatched features:** `k2-fsa/OmniVoice` (fp16: 1.6 GB loaded, 600+ languages, voice cloning and voice design). It runs on CPU because MPS hangs on the M2; at about 37x realtime it is slow but usable for non-realtime work. Its code is Apache-2.0, while its pre-trained weights are CC-BY-NC (non-commercial) according to the model card.

**Tier 2 — tiny pure-CPU ONNX:** Piper `en_US-hfc_female-medium` (63 MB voice, 262 MB peak RSS, 22.05 kHz, MIT). It has the smallest download and a simple CPU-only setup, with a fixed voice per voice model and a slower first run.

- If you want the **lowest measured peak RSS**: `facebook/mms-tts-eng` (216 MB), keeping its non-commercial license in mind.
- If you need **many languages without cloning**: `facebook/mms-tts-<lang>` (one model per language; for example `facebook/mms-tts-hin` for Hindi has a similar footprint to `eng`).
- If you need **smallest download and pure-CPU ONNX**: Piper (63 MB voice).
- If you need **voice cloning or voice design**: OmniVoice, accepting its CPU-only speed and non-commercial weight license.
- Avoid for this class of machine: SpeechT5 (slow vocoder), Freya-TTS (214 s diffusion run; Turkish-only in the reviewed model card), and models that load well above 1.5 GB.

## 5. Artifacts

- `data/shortlist_candidates.json` — Hugging Face metadata for the 11 shortlisted models.
- `data/curated_candidates.json` — curated candidate list with download counts, sizes, and tags.
- `data/model_candidates.json` — raw Hugging Face search output.
- `scripts/bench.py` — shared harness; `scripts/bench_<model>.py` — adapters for the eight benchmarked models.
- `models/` — created locally and git-ignored: per-model WAV outputs and JSON benchmark reports.
- `docs/candidate-shortlist.md` — ranked shortlist with outcomes for every candidate.
- `docs/model-licenses.md` — third-party license notes.
- `tests/test_repo.py` — standard-library checks for data files, links, and the harness.

## 6. Quick start

Run commands from the repository root. On Windows PowerShell, activate environments with `.venv\Scripts\Activate.ps1` instead of `source .venv/bin/activate`. Never commit tokens or `.env` files.

### Kokoro-82M (best quality)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt kokoro numpy scipy
python scripts/bench.py --model kokoro_82m
```

### Inflect-Micro-v2 (fastest, 67 MB)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt numpy scipy
hf download owensong/Inflect-Micro-v2 --local-dir models/inflect_micro_v2
pip install -r models/inflect_micro_v2/requirements.txt
python scripts/bench.py --model inflect_micro_v2
```

The model repository provides its own `inference.py`; install any additional dependencies listed there if a requirements file is not present.

### OmniVoice (600+ languages, voice cloning)

```bash
python -m venv .venv312
source .venv312/bin/activate
pip install -r requirements.txt omnivoice torch numpy soundfile
python scripts/bench.py --model inflect_micro_v2
python scripts/bench.py --model omnivoice
```

The OmniVoice adapter uses `models/inflect_micro_v2/inflect_micro_v2.wav` as its reference clip. Set `OMNIVOICE_REF_AUDIO` to use a different WAV.

## 7. Limitations and caveats

- **Informal quality assessment.** Voice quality was judged by listening, not with MOS, CMOS, or a listener panel. Treat rankings as a starting point, not a definitive quality ordering.
- **One sample sentence.** Each model synthesized one fixed English prompt. Long-form, multilingual, numeric, and emotional speech were not evaluated.
- **Approximate memory figures.** Peak RSS values come from process-level measurements in the original runs. The current harness reads OS peak-RSS counters where available, so freshly generated numbers may differ slightly from the historical table.
- **Snapshot drift.** Model IDs, repository sizes, download counts, and licenses change. Some upstream repositories have since been renamed or moved on Hugging Face; IDs are kept as tested.
- **Hardware-specific.** All measurements are from an Apple M2 with 8 GB unified memory using CPU/MPS. GPU results would differ substantially.
- **Skipped candidates were not tested.** Their verdicts are screening judgments, not measured benchmark results.
- **Licenses are upstream matters.** Several models are non-commercial or use custom terms. See [model-licenses.md](model-licenses.md) and verify each model card before use.
