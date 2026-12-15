import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "manifest_fleurs_bn.csv"


def load_rows():
    with MANIFEST.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_fleurs_manifest_has_300_unique_clips():
    rows = load_rows()
    assert len(rows) == 300
    assert len({row["clip_file"] for row in rows}) == 300


def test_fleurs_manifest_rows_have_reference_text():
    rows = load_rows()
    assert all(row["clip_file"].endswith(".wav") for row in rows)
    assert all(row["sentence_id"].strip() for row in rows)
    assert all(row["reference_text"].strip() for row in rows)
    assert all(int(row["num_samples"]) > 0 for row in rows)
