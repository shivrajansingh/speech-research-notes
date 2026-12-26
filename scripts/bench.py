"""Shared TTS benchmark harness: measures wall time and peak RSS, saves a WAV."""

import argparse
import importlib
import json
import sys
import time
from pathlib import Path

try:
    import psutil
except ImportError:
    psutil = None

try:
    import resource
except ImportError:
    resource = None

SAMPLE = (
    "The quick brown fox jumps over the lazy dog. "
    "Welcome to text to speech research on Apple silicon."
)
DEFAULT_OUT = Path(__file__).resolve().parents[1] / "models"


def _current_rss_bytes():
    if psutil is None:
        return None
    return psutil.Process().memory_info().rss


def _peak_rss_bytes():
    if resource is not None:
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return peak if sys.platform == "darwin" else peak * 1024
    if psutil is not None:
        info = psutil.Process().memory_info()
        return getattr(info, "peak_wset", info.rss)
    return None


def benchmark(fn, label, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_wav = out_dir / f"{label}.wav"
    base_rss = _current_rss_bytes()
    started = time.perf_counter()
    try:
        waveform, sr, info = fn(str(out_wav))
        elapsed = time.perf_counter() - started
        peak_rss = _peak_rss_bytes()
        report = {
            "model": label,
            "wall_seconds": round(elapsed, 2),
            "peak_rss_mb": round(peak_rss / 1e6, 1) if peak_rss is not None else None,
            "rss_growth_mb": (
                round((peak_rss - base_rss) / 1e6, 1)
                if peak_rss is not None and base_rss is not None
                else None
            ),
            "sample_rate": sr,
            "audio_seconds": round(len(waveform) / sr, 2)
            if waveform is not None
            else None,
            "out_wav": str(out_wav),
            "status": "OK",
        }
        if info:
            report["info"] = info
    except Exception as exc:  # noqa: BLE001
        report = {
            "model": label,
            "wall_seconds": round(time.perf_counter() - started, 2),
            "status": "FAILED",
            "error": f"{type(exc).__name__}: {exc}",
        }
    print(json.dumps(report, indent=2))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model",
        required=True,
        help="Adapter suffix, e.g. kokoro_82m loads scripts/bench_kokoro_82m.py",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUT,
        help="Directory for the WAV and JSON report",
    )
    parser.add_argument("--text", default=SAMPLE)
    args = parser.parse_args()

    sys.path.insert(0, str(Path(__file__).resolve().parent))
    module = importlib.import_module(f"bench_{args.model}")
    report = benchmark(lambda wav: module.run(args.text, wav), args.model, args.out)
    report_path = args.out / f"{args.model}.report.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
