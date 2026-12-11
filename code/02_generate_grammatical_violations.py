#!/usr/bin/env python3
"""
Step 2: the five `codemixed_grammatical_violation_*` columns.

This is the code that was run (one language at a time in Colab), with the
prompt moved to prompts/prompt_for_unnaturalistic_<language>_english.txt and the
key moved to an environment variable.

Model: Sarvam `sarvam-105b-conversations`, temperature 0.2, top_p 1,
max_tokens 2048, JSON response format, streamed.

Rows whose response was not valid JSON were retried one by one; rows that still
failed were left unchanged. The per-type metadata returned by the model
(level_of_mixing, matrix_language, embedded_language, type_of_violation) is saved
as characteristics.

Usage:
    export SARVAM_API_KEY=...
    python 02_generate_grammatical_violations.py --in-dir step1 --out-dir step2 [--lang te]
"""
import argparse
import json
import os

from common import LANGS, call_sarvam_chat, fill_prompt, load_prompt, read_jsonl, write_jsonl

TYPE_KEYS = {
    "type_1": ("type_1_mop_violation", "codemixed_unnaturalistic_mop_violation"),
    "type_2": ("type_2_early_morpheme_violation", "codemixed_unnaturalistic_early_morpheme_violation"),
    "type_3": ("type_3_smp_violation", "codemixed_unnaturalistic_smp_violation"),
    "type_4": ("type_4_equivalence_violation", "codemixed_unnaturalistic_equivalence_constraint_violation"),
    "type_5": ("type_5_hybrid_composite_friction", "codemixed_unnaturalistic_hybrid_violation"),
}


def process(rows, lang, max_retries=3):
    template = load_prompt("unnaturalistic", lang)
    characteristics = []
    for row in rows:
        output = None
        for _ in range(max_retries):
            output = call_sarvam_chat(
                fill_prompt(template, lang, row["monolingual_native"], row["transliterated"]),
                max_tokens=2048)
            if output and "unnaturalistic_generations" in output:
                break
        if not output or "unnaturalistic_generations" not in output:
            print(f"{lang} row {row['row_id']}: no valid JSON, left unchanged")
            continue
        gens = output["unnaturalistic_generations"]
        characteristics.append({
            "row_id": row["row_id"],
            "requirements_met": output.get("requirements_met", False),
            "unnaturalistic_characteristics": {t: gens.get(k, {}) for t, (k, _) in TYPE_KEYS.items()},
        })
        for _, (key, col) in TYPE_KEYS.items():
            row[col] = gens.get(key, {}).get("text", "")
    return rows, characteristics


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--lang", choices=list(LANGS), default=None)
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    for lang in ([args.lang] if args.lang else LANGS):
        rows = read_jsonl(os.path.join(args.in_dir, f"{lang}.jsonl"))
        rows, chars = process(rows, lang)
        write_jsonl(rows, os.path.join(args.out_dir, f"{lang}.jsonl"))
        with open(os.path.join(args.out_dir, f"{lang}_unnaturalistic_characteristics.json"), "w",
                  encoding="utf-8") as f:
            json.dump(chars, f, indent=4, ensure_ascii=False)
        print(f"{lang}: {len(chars)} rows generated")


if __name__ == "__main__":
    main()
