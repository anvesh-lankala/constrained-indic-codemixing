#!/usr/bin/env python3
"""
Step 1b: `codemixed_unconstrained_script_mixed`.

This is the code that was run. It calls the Sarvam Translate API
(model `mayura:v1`) in `code-mixed` mode on the native-script sentence with
international numerals and no output_script override, so Indic words stay in
native script and English insertions stay in Latin script.

Not preserved (run by a collaborator): the calls that produced
`monolingual_english`, `codemixed_unconstrained_script_roman` and
`codemixed_unconstrained_script_native`. Those also came from Sarvam's translation
API (see the dataset card).

Usage:
    pip install sarvamai
    export SARVAM_API_KEY=...
    python 01_generate_unconstrained_mixed_script.py --in-dir base_rows --out-dir step1
"""
import argparse
import os

from sarvamai import SarvamAI

from common import LANGS, SARVAM_LANG_CODES, read_jsonl, write_jsonl


def generate_mixed_script(client, native_text, target_lang_code):
    try:
        response = client.text.translate(
            input=native_text,
            source_language_code="auto",
            target_language_code=target_lang_code,
            model="mayura:v1",
            numerals_format="international",
            mode="code-mixed",
        )
        return response.translated_text.strip()
    except Exception as e:
        print(f"Translate failed for '{native_text[:25]}...': {e}")
        return native_text  # original behaviour: fall back to the input text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

    for lang in LANGS:
        rows = read_jsonl(os.path.join(args.in_dir, f"{lang}.jsonl"))
        for r in rows:
            r["codemixed_unconstrained_script_mixed"] = generate_mixed_script(
                client, r["monolingual_native"], SARVAM_LANG_CODES[lang])
        write_jsonl(rows, os.path.join(args.out_dir, f"{lang}.jsonl"))
        print(f"{lang}: done")


if __name__ == "__main__":
    main()
