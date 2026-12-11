# Code

Scripts used to build `Constrained_Indic_Codemixing`. They were originally run as Colab
notebooks, one language at a time. API keys have been removed: set `SARVAM_API_KEY` and, for
pushing, `HF_TOKEN` as environment variables.

| Step | Script | Produces | Status |
| :-- | :-- | :-- | :-- |
| 0 | [`00_select_base_rows.py`](00_select_base_rows.py) | `row_id`, `monolingual_native`, `transliterated` (first 200 usable rows of each Filtered Dakshina split) | **Reconstructed.** The original was run by a collaborator. The selection rule was recovered by matching the published rows against Filtered Dakshina. |
| 1a | not included | `monolingual_english`, `codemixed_unconstrained_script_roman`, `codemixed_unconstrained_script_native` | **Not preserved.** Run by a collaborator with Sarvam AI's translation API. |
| 1b | [`01_generate_unconstrained_mixed_script.py`](01_generate_unconstrained_mixed_script.py) | `codemixed_unconstrained_script_mixed` | Original code. Sarvam Translate `mayura:v1`, `mode="code-mixed"`. |
| 2 | [`02_generate_grammatical_violations.py`](02_generate_grammatical_violations.py) | the five `codemixed_grammatical_violation_*` columns + violation characteristics | Original code. Sarvam `sarvam-105b-conversations`, prompts in `prompts/prompt_for_unnaturalistic_*`. |
| 3 | [`03_generate_grammatically_constrained.py`](03_generate_grammatically_constrained.py) | `codemixed_grammatically_constrained` + its characteristics | Original code. Sarvam `sarvam-105b-conversations`, prompts in `prompts/prompt_for_naturalistic_*`. |
| 4 | [`04_merge_rename_publish.py`](04_merge_rename_publish.py) | final column names and order, `characteristics/*.jsonl` | Original code, adapted to local files. |
| – | [`05_compute_cmi_metrics.py`](05_compute_cmi_metrics.py) | per-sentence P, f_p, f_m, CMI v1, CMI v2, M-Index | Metric engine used on an earlier version; adapted to current column names. Metrics are not shipped in this release. |

`common.py` holds the shared prompt loader and the Sarvam chat call (streamed, JSON mode,
temperature 0.2, top_p 1).

Note on naming: during development the generated columns were first called "naturalistic"
(Sarvam translations) and "unnaturalistic" (violations). Step 4 renames them to the published
names: the Sarvam translations became `codemixed_unconstrained_*`, the MLF-guided sentence became
`codemixed_grammatically_constrained`, and the violations became
`codemixed_grammatical_violation_*`. The file names in `prompts/` still use the working names.

Expect regenerated outputs to differ from the published ones: the models are sampled
(temperature 0.2) and the hosted APIs change over time.
