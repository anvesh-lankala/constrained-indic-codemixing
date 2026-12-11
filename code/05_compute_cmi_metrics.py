#!/usr/bin/env python3
"""
Optional: code-mixing metrics (P, f_p, f_m, CMI v1, CMI v2, M-Index) per sentence.

This is the metric engine that was used on an earlier version of the dataset
(when the columns were called CM_roman, CM_native, CM_unnaturalistic_1..5). The
tagging and formulas are unchanged; only the input/output handling was adapted to
the current column names. Metrics are NOT shipped in the current release; run
this script to compute them.

Token language identification is heuristic and dictionary based:
  * native-script characters (Unicode block of the language) -> Indic (native)
  * NLTK English word list + a small override list           -> English
  * words seen in the romanized side of Filtered_Dakshina    -> Indic (romanized)
  * digits / punctuation-only tokens                          -> U (language-independent)
  * a word in both lexicons defaults to English
This is a rough approximation of the token-level tagging described in
Das & Gambäck (2014); see docs/metrics.md for the definitions and caveats.

Usage:
    pip install datasets nltk
    python 05_compute_cmi_metrics.py --out-dir metrics
"""
import argparse
import json
import os
import re
from collections import Counter

import nltk
from datasets import load_dataset

from common import LANGS

DATASET_REPO = "Anvesh-Lankala/Constrained_Indic_Codemixing"
DAKSHINA_REPO = "Anvesh-Lankala/Filtered_Dakshina_Dataset"

TEXT_COLUMNS = [
    "monolingual_english", "monolingual_native", "transliterated",
    "codemixed_grammatically_constrained",
    "codemixed_unconstrained_script_roman", "codemixed_unconstrained_script_native",
    "codemixed_unconstrained_script_mixed",
    "codemixed_grammatical_violation_mop", "codemixed_grammatical_violation_early_morpheme",
    "codemixed_grammatical_violation_smp", "codemixed_grammatical_violation_equivalence",
    "codemixed_grammatical_violation_hybrid",
]

SCRIPT_PATTERNS = {
    "hi": re.compile(r"[ऀ-ॿ]"),
    "mr": re.compile(r"[ऀ-ॿ]"),
    "bn": re.compile(r"[ঀ-৿]"),
    "ta": re.compile(r"[஀-௿]"),
    "te": re.compile(r"[ఀ-౿]"),
    "kn": re.compile(r"[ಀ-೿]"),
}

ENGLISH_OVERRIDES = {"the", "a", "an", "is", "are", "was", "were", "to", "in", "of", "and", "that",
                     "this", "it", "for", "on", "with", "as", "at", "by", "but", "not", "or"}
INDIC_OVERRIDES = {"ki", "ke", "ka", "ko", "ne", "se", "mein", "par", "hai", "hain", "tha", "thi",
                   "hoon", "aur", "ye", "wo"}


def build_lexicons():
    nltk.download("words", quiet=True)
    from nltk.corpus import words
    english = {w.lower() for w in words.words()}
    english.update(["the", "is", "a", "to", "and", "of", "in", "it", "for", "on", "with", "as", "this",
                    "that", "are", "was", "be", "or", "by", "from", "at", "an", "not", "review", "budget",
                    "committee", "movies", "stallone", "genetically"])
    dak = load_dataset(DAKSHINA_REPO)
    indic = {}
    for lang in LANGS:
        vocab = set()
        for text in dak[lang]["romanized"]:
            vocab.update(re.sub(r"[^\w\s]", "", str(text)).lower().split())
        indic[lang] = vocab
    return english, indic


def classify_token(token, lang, english, indic):
    clean = re.sub(r"[^\w\s]", "", token).strip()
    if not clean or clean.isdigit():
        return "U"
    if SCRIPT_PATTERNS[lang].search(clean):
        return "L_INDIC_NATIVE"
    low = clean.lower()
    if low in ENGLISH_OVERRIDES:
        return "L_ENG"
    if low in INDIC_OVERRIDES:
        return "L_INDIC_ROMAN"
    in_en, in_in = low in english, low in indic[lang]
    if in_in and not in_en:
        return "L_INDIC_ROMAN"
    return "L_ENG"  # English-only, ambiguous (defaults to English) or unknown Latin word


def compute_metrics(text, lang, english, indic):
    zero = {"N": 0, "P": 0, "f_p": 0.0, "f_m": 0.0, "cmi_v1": 0.0, "cmi_v2": 0.0, "m_index": 0.0}
    if not isinstance(text, str) or not text.strip():
        return zero
    tags = [t for t in (classify_token(w, lang, english, indic) for w in text.split()) if t != "U"]
    N = len(tags)
    if N == 0:
        return zero
    P = sum(1 for a, b in zip(tags, tags[1:]) if a != b)
    counts = Counter(tags)
    max_t = max(counts.values())
    k = len(counts)
    f_p = P / N
    f_m = (N - max_t) / N
    cmi_v1 = 100.0 * (1.0 - max_t / N)
    cmi_v2 = 100.0 * ((N - max_t + P) / (2.0 * N))
    if k > 1:
        s = sum((c / N) ** 2 for c in counts.values())
        m_index = (1.0 - s) / ((k - 1) * s)
    else:
        m_index = 0.0
    return {"N": N, "P": P, "f_p": round(f_p, 4), "f_m": round(f_m, 4), "cmi_v1": round(cmi_v1, 2),
            "cmi_v2": round(cmi_v2, 2), "m_index": round(m_index, 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="metrics")
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    english, indic = build_lexicons()
    for lang in LANGS:
        ds = load_dataset(DATASET_REPO, lang, split="train")
        out = []
        for row in ds:
            out.append({"row_id": row["row_id"],
                        **{c: compute_metrics(row.get(c), lang, english, indic) for c in TEXT_COLUMNS}})
        with open(os.path.join(args.out_dir, f"metrics_{lang}.json"), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
        print(f"{lang}: metrics for {len(out)} rows")


if __name__ == "__main__":
    main()
