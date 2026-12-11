#!/usr/bin/env python3
"""
Download the grammatical-violation characteristics files from the Hugging Face copy of this
dataset into characteristics/.

Usage (from the repository root):
    pip install huggingface_hub
    python scripts/download_violation_characteristics.py          # the 6 violation files only
    python scripts/download_violation_characteristics.py --all    # every file in data/ and characteristics/

The Hugging Face repository is public, so no token is needed.
"""
import argparse
from pathlib import Path

from huggingface_hub import snapshot_download

REPO_ID = "Anvesh-Lankala/Constrained_Indic_Codemixing"
ROOT = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true",
                    help="also re-download data/*.jsonl and the constrained characteristics")
    args = ap.parse_args()
    patterns = (["data/*.jsonl", "characteristics/*.jsonl"] if args.all
                else ["characteristics/*_grammatical_violation_characteristics.jsonl"])
    snapshot_download(repo_id=REPO_ID, repo_type="dataset", allow_patterns=patterns,
                      local_dir=str(ROOT))
    for p in sorted((ROOT / "characteristics").glob("*.jsonl")):
        print(f"{p.relative_to(ROOT)}  {p.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
