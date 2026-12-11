#!/usr/bin/env python3
"""
Step 3: `codemixed_grammatically_constrained`.

This is the code that was run (one language at a time in Colab), with the
prompt moved to prompts/prompt_for_naturalistic_<language>_english.txt and the
key moved to an environment variable.

Model: Sarvam `sarvam-105b-conversations`, temperature 0.2, top_p 1,
max_tokens 1024, JSON response format, streamed. The prompt asks for a single
code-mixed sentence that obeys the Matrix Language Frame model (one Indic matrix
language, Indic system morphemes, Indic word order, switches only at equivalent
boundaries, 1 to 4 switch points).

In the original run, failed rows were retried individually. One Telugu row
(row_id 61) failed repeatedly and was completed by hand.

Usage:
    export SARVAM_API_KEY=...
    python 03_generate_grammatically_constrained.py --in-dir step2 --out-dir step3 [--lang te]
"""
import argparse
import json
import os

from common import LANGS, call_sarvam_chat, fill_prompt, load_prompt, read_jsonl, write_jsonl


def process(rows, lang, max_retries=3):
    template = load_prompt("naturalistic", lang)
    characteristics = []
    for row in rows:
        output = None
        for _ in range(max_retries):
            output = call_sarvam_chat(
                fill_prompt(template, lang, row["monolingual_native"], row["transliterated"]),
                max_tokens=1024)
            if output and "grammatical_codemixing" in output:
                break
        if not output or "grammatical_codemixing" not in output:
            print(f"{lang} row {row['row_id']}: no valid JSON, needs manual completion")
            continue
        gen = output["grammatical_codemixing"]
        characteristics.append({
            "row_id": row["row_id"],
            "requirements_met": output.get("requirements_met", False),
            "grammatical_characteristics": gen,
        })
        row["codemixed_grammatical"] = gen.get("text", "")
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
        write_jsonl(rows, os.path.join(args.out_dir, f"{lang}_with_grammatical.jsonl"))
        with open(os.path.join(args.out_dir, f"{lang}_grammatical_characteristics.json"), "w",
                  encoding="utf-8") as f:
            json.dump(chars, f, indent=4, ensure_ascii=False)
        print(f"{lang}: {len(chars)} rows generated")


if __name__ == "__main__":
    main()
