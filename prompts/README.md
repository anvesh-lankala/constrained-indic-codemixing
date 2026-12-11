# Prompts

All prompts are stored as plain text. Placeholders are filled with `str.replace`:
`{TARGET_LANG_NAME}` (e.g. `Telugu`), `{pure_text}` (native-script sentence) and
`{transliterated_text}` (romanized sentence). Each file is wrapped in Python triple quotes
(`"""`), which the scripts strip.

## Prompts used for the released columns

Both sets were run with Sarvam `sarvam-105b-conversations` (temperature 0.2, JSON mode).

| File | Produces | Output JSON |
| :-- | :-- | :-- |
| `prompt_for_naturalistic_<language>_english.txt` | `codemixed_grammatically_constrained` | `{"requirements_met": bool, "grammatical_codemixing": {"text", "level_of_mixing", "matrix_language", "embedded_language"}}` |
| `prompt_for_unnaturalistic_<language>_english.txt` | the five `codemixed_grammatical_violation_*` columns | `{"requirements_met": bool, "unnaturalistic_generations": {"type_1_mop_violation": {...}, "type_2_early_morpheme_violation": {...}, "type_3_smp_violation": {...}, "type_4_equivalence_violation": {...}, "type_5_hybrid_composite_friction": {...}}}`, each with `text`, `level_of_mixing`, `matrix_language`, `embedded_language`, `type_of_violation` |

"Naturalistic" and "unnaturalistic" are the working names from development. In the released
data they correspond to "grammatically constrained" and "grammatical violation."

Each prompt has the same parts: (1) theoretical definitions (code-mixing vs borrowing, Matrix
Language Frame, 4-M model, MOP, SMP, Equivalence Constraint, EL islands), (2) the rules to obey
or the five violation types to commit, (3) negative examples with the reason they are wrong
(EL-island save, nonce borrowing, word salad, safe equivalence), (4) generation requirements,
(5) a worked example in the target language, (6) the JSON schema.

## Earlier iterations (not used for the released columns)

Kept to document how the design evolved. Only the Hindi version of each earlier prompt is stored
here; the other languages differ mainly in the language name and the examples.

- `earlier_iterations/gpt_5.6_luna_unnaturalistic/`: the first unnaturalistic prompts, run with
  GPT-5.6 Luna Pro through OpenRouter. They asked for five sentences covering three violation
  types (MOP, SMP, free morpheme) with a self-reported "code-mixing density." These outputs were
  replaced by the five-type Sarvam generation above, which separates the early system morpheme,
  Equivalence Constraint and hybrid cases.
- `earlier_iterations/eleven_condition_matrix/`: an initial design that asked one model to
  produce, per sentence, one English translation, five naturalistic and five unnaturalistic
  code-mixed variants (11 conditions) for all 12 Dakshina languages. The project was later
  narrowed to six languages and split into separate, more controlled generation steps.
