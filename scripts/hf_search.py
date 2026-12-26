"""Search Hugging Face for text-to-speech models, sorted by downloads."""

import argparse
import json
import os
from pathlib import Path

from huggingface_hub import HfApi

DEFAULT_OUTPUT = Path(__file__).resolve().parents[1] / "data" / "model_candidates.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--query", default="text-to-speech")
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    api = HfApi(token=os.getenv("HF_TOKEN"))
    models = api.list_models(
        search=args.query,
        sort="downloads",
        limit=args.limit,
        pipeline_tag="text-to-speech",
    )
    rows = []
    for model in models:
        try:
            info = api.model_info(model.id, files_metadata=True)
            sizes = [s.size for s in (info.siblings or []) if s.size]
            size = sum(sizes) if sizes else None
        except Exception as exc:  # noqa: BLE001
            size = f"ERR {exc}"
        rows.append(
            {
                "model": model.id,
                "downloads": model.downloads,
                "likes": model.likes,
                "size_bytes": size,
                "tags": model.tags or [],
            }
        )
        print(json.dumps(rows[-1]))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
