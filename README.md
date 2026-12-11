# Constrained Indic Code-Mixing

[![Hugging Face dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-dataset-yellow)](https://huggingface.co/datasets/Anvesh-Lankala/Constrained_Indic_Codemixing)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY-SA 4.0](https://img.shields.io/badge/data-CC%20BY--SA%204.0-lightgrey.svg)](DATA_LICENSE.md)

This repository mirrors the dataset card, data, prompts, code and documentation of the
[Hugging Face dataset](https://huggingface.co/datasets/Anvesh-Lankala/Constrained_Indic_Codemixing),
plus the project presentation.

**Grammatically controlled code-mixing and minimal-pair violations for six Indic–English language
pairs.** Each row starts from one real, human-written sentence and gives the same meaning as:

- monolingual **English**, monolingual **native script**, and a human **romanization**;
- one code-mixed sentence generated to **obey** the grammar of code-mixing (Matrix Language Frame
  model, Equivalence Constraint);
- three code-mixed versions from a translation API with **no grammatical constraint**, in Latin,
  native and mixed script;
- five code-mixed sentences that each **break one specific rule** of code-mixing grammar.

6 language pairs × 200 rows = 1,200 rows · 13 columns · 12 sentences per row ·
Hindi, Bengali, Marathi (Indo-Aryan) and Tamil, Telugu, Kannada (Dravidian), each mixed with English

---

## Contents

- [Motivation](#motivation)
- [Quick start](#quick-start)
- [Dataset structure](#dataset-structure)
- [The grammar behind the columns](#the-grammar-behind-the-columns)
- [How the dataset was made](#how-the-dataset-was-made)
- [Repository layout](#repository-layout)
- [Intended uses](#intended-uses)
- [Known issues and limitations](#known-issues-and-limitations)
- [Version history](#version-history)
- [Citation](#citation) · [References](#references) · [License](#license)

## Motivation

Large language models handle code-mixed text (e.g. Hinglish, Tanglish) worse than either
language alone, and most code-mixed NLP datasets cannot say *why*. Two gaps motivated this
dataset:

1. **Code-mixing is rule-governed, but most synthetic datasets ignore the rules.** Linguistic work
   (Myers-Scotton's Matrix Language Frame model, Poplack's Equivalence Constraint) shows that
   bilinguals mix languages in systematic ways: one language supplies the grammatical frame and the
   other supplies content words, and switches happen only where the two grammars line up. Datasets
   built by random dictionary substitution produce single-word borrowings or ungrammatical
   "word salad," and cannot separate *how much* a sentence is mixed from *whether it is
   grammatical*.
2. **To study how models process grammar, you need minimal pairs.** If a well-formed and an
   ill-formed code-mixed sentence differ in one controlled way and share meaning with monolingual
   versions of the same sentence, differences in model behaviour (perplexity, hidden states,
   attention, probes) can be tied to a specific grammatical rule rather than to vocabulary or topic.

So each row holds one meaning in many forms: monolingual controls (as Poplack requires), a
grammatically constrained code-mixed sentence, unconstrained code-mixing from a production
translation system for comparison, and five controlled violations.

The base sentences come from the human-written [Dakshina](https://github.com/google-research-datasets/dakshina)
dataset (Roark et al., 2020) rather than model-generated text, so the monolingual and romanized
sides are authentic.

## Quick start

```python
from datasets import load_dataset

hi = load_dataset("Anvesh-Lankala/Constrained_Indic_Codemixing", "hi", split="train")
row = hi[195]
print(row["codemixed_grammatically_constrained"])
print(row["codemixed_grammatical_violation_smp"])
```

Configs: `hi`, `bn`, `mr`, `ta`, `te`, `kn` (one `train` split of 200 rows each).

From a clone of this repository, the same files load directly:

```python
from datasets import load_dataset

hi = load_dataset("json", data_files="data/hi.jsonl", split="train")
```

## Dataset structure

### Example (`hi`, `row_id` 196)

| Column | Text |
| :-- | :-- |
| `monolingual_english` | This revolt also received full support from the people. |
| `monolingual_native` | इस विद्रोह को जनता का भी भरपूर समर्थन मिला। |
| `transliterated` | is vidroh ko janta ka bhi bharpoor samarthan mila. |
| `codemixed_grammatically_constrained` | Is vidroh ko janta ka bhi full samarthan mila. |
| `codemixed_unconstrained_script_roman` | Iss revolt ko logon ka bhi full support mila. |
| `codemixed_unconstrained_script_native` | इस रिवोल्ट को लोगों का भी फ़ुल सपोर्ट मिला। |
| `codemixed_unconstrained_script_mixed` | इस revolt को लोगों का भी full support मिला। |
| `codemixed_grammatical_violation_mop` | is vidroh ko janta ka bhi samarthan mil gaya rebellion |
| `codemixed_grammatical_violation_early_morpheme` | is **The** vidroh ko janta ka bhi samarthan mila |
| `codemixed_grammatical_violation_smp` | is vidroh ko janta ka bhi samarthan **supported** mila |
| `codemixed_grammatical_violation_equivalence` | is vidroh ko janta ka bhi support mila **of rebellion** |
| `codemixed_grammatical_violation_hybrid` | is vidroh ko **The** janta ka bhi **supported** mil gaya rebellion |

(Bold added here for illustration only.)

### Columns

| # | Column | Script | Source | Description |
| :-- | :-- | :-- | :-- | :-- |
| 1 | `row_id` | – | – | 1–200 within each language. |
| 2 | `monolingual_english` | Latin | Sarvam AI translation API | English translation of the source sentence. |
| 3 | `monolingual_native` | native | Dakshina (human) | Original Wikipedia sentence in native script. |
| 4 | `transliterated` | Latin | Dakshina (human) | Native speaker's romanization of `monolingual_native`. |
| 5 | `codemixed_grammatically_constrained` | Latin | Sarvam `sarvam-105b-conversations` + MLF prompt | Code-mixed sentence generated to obey the Matrix Language Frame model and the Equivalence Constraint with the Indic language as Matrix Language (see below). |
| 6 | `codemixed_unconstrained_script_roman` | Latin | Sarvam AI translation API, code-mixed mode | Colloquial code-mixed version produced by a production translation model, with no grammatical instructions. |
| 7 | `codemixed_unconstrained_script_native` | native | Sarvam AI translation API, code-mixed mode | Same idea, with English words written in the native script. |
| 8 | `codemixed_unconstrained_script_mixed` | mixed | Sarvam Translate `mayura:v1`, code-mixed mode, default script | Indic words in native script and English words in Latin script. |
| 9 | `codemixed_grammatical_violation_mop` | Latin | Sarvam `sarvam-105b-conversations` + violation prompt | **Type 1:** Morpheme-Order Principle violation (English word order or prepositions inside the Indic frame). |
| 10 | `codemixed_grammatical_violation_early_morpheme` | Latin | same | **Type 2:** early system morpheme clash (e.g. English *the* or plural *-s* on an Indic head, double plural). |
| 11 | `codemixed_grammatical_violation_smp` | Latin | same | **Type 3:** System Morpheme Principle violation (English *-ed*/*-s* or a fully inflected English verb where an Indic light verb is required). |
| 12 | `codemixed_grammatical_violation_equivalence` | Latin | same | **Type 4:** Equivalence Constraint violation (switch at a point where the two word orders conflict, e.g. *X of Y* inside the Indic genitive). |
| 13 | `codemixed_grammatical_violation_hybrid` | Latin | same | **Type 5:** two or more of types 1–4 in one sentence. |

All values are strings except `row_id` (int64).

"Unconstrained" does not mean ungrammatical. It means the model was not told any grammatical
rules; its output reflects how a production system trained on real conversational Indic data
code-mixes. These columns are a natural-usage reference to compare against the constrained
sentence.

### Characteristics files

Each generation step also returned the model's own description of what it produced. These are
stored per language in `characteristics/`, keyed by `row_id`, without the sentence text:

```json
// characteristics/hi_grammatically_constrained_characteristics.jsonl
{"row_id": 1, "requirements_met": true,
 "grammatically_constrained_characteristics": {"level_of_mixing": "Word-level", "matrix_language": "Hindi", "embedded_language": "English"}}

// characteristics/hi_grammatical_violation_characteristics.jsonl
{"row_id": 1, "requirements_met": true,
 "grammatical_violation_characteristics": {
   "type_1": {"level_of_mixing": "Word-level", "matrix_language": "Hindi", "embedded_language": "English",
              "type_of_violation": "MOP Violation (Morpheme-Order Principle / Word Order)"},
   "type_2": {...}, "type_3": {...}, "type_4": {...},
   "type_5": {..., "type_of_violation": "Hybrid (SMP Violation + MOP Violation)"}}}
```

| Field | Values | Meaning |
| :-- | :-- | :-- |
| `requirements_met` | true / false | The model's own claim that it satisfied the prompt. |
| `level_of_mixing` | `Word-level`, `Phrase-level`, `Intra-word` | Size of the inserted unit. |
| `matrix_language` / `embedded_language` | language names | The model's labelling of which language supplies the frame and which is inserted. |
| `type_of_violation` | text | For violations; for type 5 it names the combination used (e.g. `MOP + SMP`). |

These labels are **self-reported by the generating model** and have not been human-verified.
Self-reported level of mixing for the constrained sentence:

| | hi | bn | mr | ta | te | kn |
| :-- | --: | --: | --: | --: | --: | --: |
| Word-level | 162 | 173 | 165 | 138 | 160 | 163 |
| Phrase-level | 38 | 27 | 35 | 62 | 40 | 38 |

## The grammar behind the columns

Full definitions, sources and per-language notes are in
[`docs/linguistic_framework.md`](docs/linguistic_framework.md). In short:

- **Matrix Language (ML):** the language that sets word order and grammatical markers. Here, always
  intended to be the Indic language.
- **Embedded Language (EL):** the language whose words are inserted. Here, English.
- **Morpheme-Order Principle (MOP):** word and morpheme order follow the ML (SOV, postpositions).
- **System Morpheme Principle (SMP):** grammatical markers that depend on other phrases (tense,
  agreement, case) must come from the ML. English verbs enter through an Indic **light verb**
  (*review kiya*, *review chesindi*), not as *reviewed*.
- **4-M model:** content morphemes (nouns, verb roots) mix freely; early system morphemes
  (determiners, plurals) sometimes; late outsider morphemes (agreement, case) never.
- **Equivalence Constraint:** switch only where both languages order words the same way.
- **EL island:** a complete, grammatical English phrase inside the Indic clause. Allowed, and
  explicitly **not** counted as a violation.
- **Borrowing vs code-mixing:** a single English noun in an Indic frame is ordinary borrowing, so it
  is not a violation either.

**What the constrained sentence must satisfy:** one Indic ML; Indic word order and postpositions;
no English finite verbs, conjunctions, clashing determiners or prepositions; switches only at
equivalent boundaries; 1–4 switch points; same meaning, topic and tone as the source.

**What each violation sentence must satisfy:** break exactly the assigned rule (type 5: two or
more), stay readable with the meaning recoverable, and **not** "fix" the break with an EL island,
a single borrowing, a safe clause-boundary switch, or random scrambling.

## How the dataset was made

```
Dakshina v1.0 (Google, human-written)
  └─ Copy_Dakshina_Google_research_dataset   12 languages, 119,758 native/romanized sentence pairs
      └─ Filtered_Dakshina_Dataset          8–50 words, 500 per language, seed 42
          └─ this dataset                   hi, bn, mr, ta, te, kn; first 200 usable rows each
               ├─ Sarvam translation API     → English, unconstrained code-mixing (roman, native, mixed)
               ├─ Sarvam-105B + violation prompt     → 5 grammatical violations + characteristics
               └─ Sarvam-105B + MLF prompt           → grammatically constrained + characteristics
```

**Step 0 — Base sentences.** For each language, the first 200 usable rows of the corresponding
split of [`Filtered_Dakshina_Dataset`](https://huggingface.co/datasets/Anvesh-Lankala/Filtered_Dakshina_Dataset)
(8–50 native-script words, shuffled with seed 42), kept in order. One Hindi row and three Marathi
rows were skipped and replaced by the next ones. `monolingual_native` and `transliterated` are
Dakshina's native sentence and human romanization.

**Step 1 — English translation and unconstrained code-mixing (Sarvam AI translation API).**
The English translation and the Latin-script and native-script code-mixed versions were produced
with Sarvam's translation API in code-mixed mode by a project collaborator; that code was not
preserved. The mixed-script column was produced with Sarvam Translate `mayura:v1`
(`mode="code-mixed"`, `numerals_format="international"`, default output script)
([`code/01_generate_unconstrained_mixed_script.py`](code/01_generate_unconstrained_mixed_script.py)).
Sarvam describes this model as trained on conversational, code-mixed Indic data; it does not use
any explicit linguistic theory and offers no control over the amount of mixing.

**Step 2 — Grammatical violations (Sarvam `sarvam-105b-conversations`).** For each row, the
native sentence and its romanization were sent with the language-specific violation prompt
([`prompts/prompt_for_unnaturalistic_<language>_english.txt`](prompts/)); the model returned five
sentences, one per violation type, plus characteristics. Temperature 0.2, top_p 1, JSON mode,
max 2,048 tokens. Rows with invalid JSON were retried individually
([`code/02_generate_grammatical_violations.py`](code/02_generate_grammatical_violations.py)).

**Step 3 — Grammatically constrained sentence (Sarvam `sarvam-105b-conversations`).** Same setup
with the MLF prompt ([`prompts/prompt_for_naturalistic_<language>_english.txt`](prompts/)), max
1,024 tokens. Failed rows were retried individually; Telugu row 61 failed repeatedly and was
completed by hand ([`code/03_generate_grammatically_constrained.py`](code/03_generate_grammatically_constrained.py)).

**Step 4 — Release format.** Columns were renamed to the final names and ordered, the sentence
text was removed from the characteristics files (it is already in `data/`), and everything was
saved as JSONL with one config per language
([`code/04_merge_rename_publish.py`](code/04_merge_rename_publish.py)).

An earlier version generated violations with GPT-5.6 Luna Pro (via OpenRouter) using three
violation types; it was replaced by the five-type generation above. Its prompts are kept in
[`prompts/earlier_iterations/`](prompts/earlier_iterations/).

### Structural metrics

Code-mixing metrics (switch points P, switch density f_p, CMI v1, CMI v2, M-Index) are defined in
[`docs/metrics.md`](docs/metrics.md) and can be computed with
[`code/05_compute_cmi_metrics.py`](code/05_compute_cmi_metrics.py). They are not included as columns
in this release, because the automatic word-level language tagging they rely on is heuristic.

### Human validation

A full annotation protocol (checklist, output schema, 50-row overlap set per language, Fleiss' κ
target ≥ 0.61, adjudication process) is in
[`docs/annotation_guidelines.md`](docs/annotation_guidelines.md). **Human labels are not part of
this release**; treat all generated columns as unverified model output.

## Repository layout

```
data/<lang>.jsonl                                       the dataset (6 configs)
characteristics/<lang>_grammatically_constrained_characteristics.jsonl
characteristics/<lang>_grammatical_violation_characteristics.jsonl
prompts/                                                generation prompts (+ earlier iterations)
code/                                                   pipeline scripts (see code/README.md)
docs/linguistic_framework.md                            theory, definitions, glossary, references
docs/annotation_guidelines.md                           human verification protocol
docs/metrics.md                                         code-mixing metric definitions
presentation/update_on_dataset.pptx                     project presentation (theory, design, progress)
scripts/download_violation_characteristics.py           fetches characteristics files from Hugging Face
LICENSE                                                 MIT (code, prompts, docs)
DATA_LICENSE.md                                         CC BY-SA 4.0 (data/ and characteristics/)
CITATION.cff                                            citation metadata
```

## Intended uses

The dataset was built for **controlled probing of how language models process code-mixed
grammar**. Typical uses:

- **Minimal-pair evaluation.** Compare model scores (perplexity, log-probability, acceptability
  judgments) on the constrained sentence versus each violation type, holding meaning fixed. This
  follows the minimal-pair approach to grammatical evaluation and to human-vs-model comparison in
  code-mixing (e.g. Pratapa & Choudhury, 2021; Kodali et al., 2024).
- **Mechanistic interpretability.** The columns were designed for layer-wise analysis of
  multilingual models (e.g. Llama 3.1): linear or ridge probes for Matrix Language tracking,
  logit-lens inspection at switch points, activation comparisons between well-formed and
  violating inputs, and steering experiments. Monolingual English and native versions provide the
  baselines.
- **Measuring the code-mixing gap.** Compare task performance on monolingual versus code-mixed
  inputs with the same content (Gupta et al., 2026 recommend reporting this gap).
- **Constrained versus unconstrained mixing.** Compare theory-guided code-mixing with what a
  production translation system produces, and test which humans find more natural.
- **Linguistic analysis** of how MLF constraints play out in Indo-Aryan versus Dravidian
  languages, and of script choice in code-mixed text.

**Not intended for:** training production translation systems (the data is small and largely
synthetic), or as ground truth for "how people actually talk" without the human validation step.

## Known issues and limitations

Data quality notes found while documenting this release:

- **Constrained sentence identical to the romanization in 37 rows** (hi 4, bn 10, mr 9, ta 1,
  te 6, kn 7). In these rows the model returned the source romanization unchanged; the only
  English in them is what Dakshina already contained.
- **Some constrained sentences change the meaning** by adding words (e.g. hi row 121 appends
  *for the rituals*). Check Part A of the annotation guidelines before relying on semantic
  equivalence.
- **Kannada row 177:** the four violation columns other than MOP are empty, and the MOP column is
  truncated.
- **A few violation sentences equal the source romanization** (up to 2 rows per language for MOP,
  occasionally for other types).
- **Telugu rows 61, 70 and 82:** `monolingual_native` is missing some spaces compared with the
  Dakshina source.
- **Characteristics:** `kn_grammatically_constrained_characteristics.jsonl` contains row 104 twice.
- **Model-generated and unverified.** English translations, all code-mixed columns and all
  characteristics are model output. The violation labels say what the model was asked to do,
  not what a linguist confirmed. Some outputs may violate a different rule than labelled, or
  none.
- **Indic is always the Matrix Language** in the constrained sentence; English-matrix code-mixing
  is not covered.
- **Domain:** encyclopedic Wikipedia sentences, more formal than everyday conversation.
- **Romanization is unstandardised:** the same word can be spelled differently across columns.
- **Size:** 200 rows per language suits evaluation and probing, not training.
- **Reproducibility:** generation used hosted APIs with sampling (temperature 0.2); rerunning will
  not reproduce the exact text.

## Version history

This repository was previously named `Naturalistic_and_Unnaturalistic_Codemixed` and then
`Structural_CodeMixing_Indic`; both old URLs redirect here. Column names changed with it:
`CM_roman` / `CM_native` / `CM_mixed_script` → `codemixed_unconstrained_script_*`,
`codemixed_grammatical` → `codemixed_grammatically_constrained`, and
`CM_unnaturalistic_*` / `codemixed_unnaturalistic_*` → `codemixed_grammatical_violation_*`.

## Citation

If you use this dataset, please cite it and the Dakshina dataset it is built on:

```bibtex
@misc{lankala2026constrainedindiccodemixing,
    title = {Constrained Indic Code-Mixing: Grammatically Controlled Code-Mixing and Minimal-Pair Violations for Six Indic--English Language Pairs},
    author = {Lankala, Anvesh},
    year = {2026},
    howpublished = {\url{https://huggingface.co/datasets/Anvesh-Lankala/Constrained_Indic_Codemixing}}
}

@inproceedings{roark-etal-2020-processing,
    title = "Processing {South} {Asian} Languages Written in the {Latin} Script: the {Dakshina} Dataset",
    author = "Roark, Brian and Wolf-Sonkin, Lawrence and Kirov, Christo and Mielke, Sabrina J. and
              Johny, Cibu and Demir{\c{s}}ahin, I{\c{s}}in and Hall, Keith",
    booktitle = "Proceedings of the 12th Language Resources and Evaluation Conference (LREC)",
    year = "2020",
    url = "https://aclanthology.org/2020.lrec-1.294",
    pages = "2413--2423"
}
```

## References

Linguistic theory
- Myers-Scotton, C. 1993. *Duelling Languages: Grammatical Structure in Codeswitching*. Clarendon Press.
- Myers-Scotton, C. 2002. *Contact Linguistics: Bilingual Encounters and Grammatical Outcomes*. Oxford University Press.
- Myers-Scotton, C. 2005. Uniform structure: Looking beyond the surface in explaining codeswitching. *Rivista di Linguistica* 17(1): 15–34.
- Poplack, S. 1980. Sometimes I'll start a sentence in Spanish y termino en español: toward a typology of code-switching. *Linguistics* 18: 581–618.
- Poplack, S. 2015. Code-switching (linguistic). *International Encyclopedia of the Social & Behavioral Sciences*, 2nd ed. Elsevier.
- Muysken, P. 2000. *Bilingual Speech: A Typology of Code-Mixing*. Cambridge University Press.
- Pierson, S. G. 2017. *Codeswitching in Hiaki Conversational Discourse: An Evaluation of Myers-Scotton's Matrix Language Frame Model*. Honors thesis, Oberlin College.
- Harya, T. D. 2018. Sociolinguistics (Code: Code Switching and Code Mixing). *LENTERA: Jurnal Ilmiah Kependidikan* 11: 87–98.

Metrics
- Das, A. and B. Gambäck. 2014. Identifying Languages at the Word Level in Code-Mixed Indian Social Media Text. *ICON 2014*.
- Gambäck, B. and A. Das. 2016. Comparing the Level of Code-Switching in Corpora. *LREC 2016*.

Code-mixing and LLMs
- Gupta, H., P. Jayarao, C. Dwivedi and N. Varshney. 2026. Code-Mixing and Code-Switching for Text in the LLM Era: A Playbook of Models, Data, Evaluation, and Open Problems. arXiv:2602.11181.
- Pratapa, A. and M. Choudhury. 2021. Comparing Grammatical Theories of Code-Mixing. *W-NUT 2021*: 158–167.
- Kodali, P. et al. 2024. From Human Judgements to Predictive Models: Unravelling Acceptability in Code-Mixed Sentences. arXiv:2405.05572.
- Choudhary, M., M. Jindal, G. Aeron and M. Choudhury. Do LLMs Model Human Linguistic Variation? A Case Study in Hindi-English Verb Code-Mixing.

Base data
- Roark, B. et al. 2020. Processing South Asian Languages Written in the Latin Script: the Dakshina Dataset. *LREC 2020*: 2413–2423.

## License

- **Code, prompts, documentation and presentation:** [MIT](LICENSE).
- **Data (`data/` and `characteristics/`):** [CC BY-SA 4.0](DATA_LICENSE.md). The source sentences
  come from the Dakshina dataset (Google Research, CC BY-SA 4.0), so this adaptation carries the
  same ShareAlike license. Generated text was produced through Sarvam AI's APIs; check Sarvam's
  terms of use if you plan commercial use.
