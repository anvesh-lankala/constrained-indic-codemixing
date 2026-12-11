#!/usr/bin/env python3
"""
Step 0: choose the 200 base sentences per language.

RECONSTRUCTED. The original selection was run by a collaborator and the code was
not preserved. This script reproduces the outcome, which was verified against the
published data: for each language the 200 rows are the first rows of the matching
split of `Anvesh-Lankala/Filtered_Dakshina_Dataset`, in the same order, with a few
rows skipped (listed in SKIPPED_POSITIONS, 0-based positions in the Filtered split).

Kept columns (renamed later): native -> monolingual_native, romanized -> transliterated.

Usage:
    pip install datasets
    python 00_select_base_rows.py --out-dir base_rows
"""
import argparse
import os

from datasets import load_dataset

from common import LANGS, write_jsonl

FILTERED_REPO = "Anvesh-Lankala/Filtered_Dakshina_Dataset"
N_ROWS = 200
# Rows of the Filtered split that were not used (found by comparing with the published data).
SKIPPED_POSITIONS = {"hi": [25], "mr": [36, 74, 138]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="base_rows")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    for lang in LANGS:
        split = load_dataset(FILTERED_REPO, split=lang)
        skip = set(SKIPPED_POSITIONS.get(lang, []))
        rows = []
        for pos, ex in enumerate(split):
            if pos in skip:
                continue
            rows.append({"row_id": len(rows) + 1,
                         "monolingual_native": ex["native"],
                         "transliterated": ex["romanized"]})
            if len(rows) == N_ROWS:
                break
        write_jsonl(rows, os.path.join(args.out_dir, f"{lang}.jsonl"))
        print(f"{lang}: {len(rows)} rows")


if __name__ == "__main__":
    main()
