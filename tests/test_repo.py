import contextlib
import importlib.util
import io
import json
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("bench", ROOT / "scripts" / "bench.py")
bench = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(bench)


class RepositoryTests(unittest.TestCase):
    def test_data_files_are_valid_json_lists(self):
        for name in (
            "curated_candidates.json",
            "model_candidates.json",
            "shortlist_candidates.json",
        ):
            rows = json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
            self.assertIsInstance(rows, list)
            self.assertTrue(rows)
            for row in rows:
                self.assertIn("model", row)
                self.assertIn("size_bytes", row)

    def test_shortlist_has_eleven_unique_models(self):
        rows = json.loads(
            (ROOT / "data" / "shortlist_candidates.json").read_text(encoding="utf-8")
        )
        models = [row["model"] for row in rows]
        self.assertEqual(len(models), 11)
        self.assertEqual(len(set(models)), 11)
        self.assertIn("hexgrad/Kokoro-82M", models)
        self.assertIn("owensong/Inflect-Micro-v2", models)

    def test_relative_markdown_links_exist(self):
        link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
        docs = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
        for doc in docs:
            text = doc.read_text(encoding="utf-8")
            for target in link_re.findall(text):
                target = target.split("#", 1)[0]
                if not target or "://" in target or target.startswith("mailto:"):
                    continue
                with self.subTest(doc=str(doc.relative_to(ROOT)), target=target):
                    self.assertTrue((doc.parent / target).exists())

    def test_benchmark_harness_records_success(self):
        def fake_run(out_wav):
            Path(out_wav).write_bytes(b"RIFF")
            return [0.0] * 24000, 24000, {}

        with tempfile.TemporaryDirectory() as tmp:
            with contextlib.redirect_stdout(io.StringIO()):
                report = bench.benchmark(fake_run, "dummy", tmp)
            self.assertEqual(report["status"], "OK")
            self.assertEqual(report["model"], "dummy")
            self.assertEqual(report["sample_rate"], 24000)
            self.assertEqual(report["audio_seconds"], 1.0)
            self.assertIn("peak_rss_mb", report)
            self.assertTrue((Path(tmp) / "dummy.wav").exists())

    def test_benchmark_harness_records_failure(self):
        def failing_run(out_wav):
            raise RuntimeError("boom")

        with tempfile.TemporaryDirectory() as tmp:
            with contextlib.redirect_stdout(io.StringIO()):
                report = bench.benchmark(failing_run, "broken", tmp)
            self.assertEqual(report["status"], "FAILED")
            self.assertIn("RuntimeError: boom", report["error"])


if __name__ == "__main__":
    unittest.main()
