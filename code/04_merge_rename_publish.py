#!/usr/bin/env python3
"""
Step 4: final column names, column order and characteristics files.

This is the code that was run, reorganised to work on local files. It
  * renames the working column names to the published ones,
  * enforces the published column order,
  * strips the duplicated "text" field from the characteristics and writes them
    as JSONL (characteristics/<lang>_grammatical_violation_characteristics.jsonl and
    characteristics/<lang>_grammatically_constrained_characteristics.jsonl),
  * optionally uploads data/ and characteristics/ to the Hub.

Usage:
    python 04_merge_rename_publish.py --in-dir step3 --out-dir release
    HF_TOKEN=... python 04_merge_rename_publish.py --in-dir step3 --out-dir release --push <user>/<repo>
"""
import argparse
import json
import os

from common import LANGS, read_jsonl, write_jsonl

RENAME_MAP = {
    "codemixed_naturalistic_script_roman": "codemixed_unconstrained_script_roman",
    "codemixed_naturalistic_script_native": "codemixed_unconstrained_script_native",
    "codemixed_naturalistic_script_mixed": "codemixed_unconstrained_script_mixed",
    "codemixed_grammatical": "codemixed_grammatically_constrained",
    "codemixed_unnaturalistic_mop_violation": "codemixed_grammatical_violation_mop",
    "codemixed_unnaturalistic_early_morpheme_violation": "codemixed_grammatical_violation_early_morpheme",
    "codemixed_unnaturalistic_smp_violation": "codemixed_grammatical_violation_smp",
    "codemixed_unnaturalistic_equivalence_constraint_violation": "codemixed_grammatical_violation_equivalence",
    "codemixed_unnaturalistic_hybrid_violation": "codemixed_grammatical_violation_hybrid",
}

COLUMN_ORDER = [
    "row_id",
    "monolingual_english",
    "monolingual_native",
    "transliterated",
    "codemixed_grammatically_constrained",
    "codemixed_unconstrained_script_roman",
    "codemixed_unconstrained_script_native",
    "codemixed_unconstrained_script_mixed",
    "codemixed_grammatical_violation_mop",
    "codemixed_grammatical_violation_early_morpheme",
    "codemixed_grammatical_violation_smp",
    "codemixed_grammatical_violation_equivalence",
    "codemixed_grammatical_violation_hybrid",
]


def strip_text(d):
    if isinstance(d, dict):
        d = dict(d)
        d.pop("text", None)
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True, help="folder with step-3 outputs")
    ap.add_argument("--violations-dir", default=None,
                    help="folder with <lang>_unnaturalistic_characteristics.json (default: --in-dir)")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--push", default=None)
    args = ap.parse_args()
    vdir = args.violations_dir or args.in_dir
    os.makedirs(os.path.join(args.out_dir, "data"), exist_ok=True)
    os.makedirs(os.path.join(args.out_dir, "characteristics"), exist_ok=True)

    for lang in LANGS:
        rows = read_jsonl(os.path.join(args.in_dir, f"{lang}_with_grammatical.jsonl"))
        out_rows = []
        for r in rows:
            r = {RENAME_MAP.get(k, k): v for k, v in r.items()}
            out_rows.append({c: r.get(c) for c in COLUMN_ORDER})
        write_jsonl(out_rows, os.path.join(args.out_dir, "data", f"{lang}.jsonl"))

        with open(os.path.join(vdir, f"{lang}_unnaturalistic_characteristics.json"), encoding="utf-8") as f:
            unnat = json.load(f)
        write_jsonl([{
            "row_id": it["row_id"],
            "requirements_met": it.get("requirements_met", True),
            "grammatical_violation_characteristics": {
                t: strip_text(v) for t, v in it.get("unnaturalistic_characteristics", {}).items()},
        } for it in unnat], os.path.join(args.out_dir, "characteristics",
                                         f"{lang}_grammatical_violation_characteristics.jsonl"))

        with open(os.path.join(args.in_dir, f"{lang}_grammatical_characteristics.json"), encoding="utf-8") as f:
            gram = json.load(f)
        write_jsonl([{
            "row_id": it["row_id"],
            "requirements_met": it.get("requirements_met", True),
            "grammatically_constrained_characteristics": strip_text(it.get("grammatical_characteristics", {})),
        } for it in gram], os.path.join(args.out_dir, "characteristics",
                                        f"{lang}_grammatically_constrained_characteristics.jsonl"))
        print(f"{lang}: {len(out_rows)} rows")

    if args.push:
        from huggingface_hub import HfApi
        api = HfApi(token=os.environ.get("HF_TOKEN"))
        for sub in ("data", "characteristics"):
            api.upload_folder(folder_path=os.path.join(args.out_dir, sub), path_in_repo=sub,
                              repo_id=args.push, repo_type="dataset")


if __name__ == "__main__":
    main()
