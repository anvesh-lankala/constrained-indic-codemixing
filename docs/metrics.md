# Code-mixing metrics

Definitions of the structural metrics used to describe how much, and how, a sentence mixes
languages. They can be computed with [`code/05_compute_cmi_metrics.py`](../code/05_compute_cmi_metrics.py).
Metric values are **not** included in the current release.

## Notation

For one sentence (utterance):

- **n**: all tokens.
- **u**: language-independent tokens (named entities, punctuation/symbols/emoji, acronyms,
  numerals).
- **N = n − u**: language-dependent tokens.
- **t_Li**: number of tokens in language *i*; **max(t_Li)** is the count of the dominant language
  (taken as the Matrix Language for counting purposes).
- **P**: switch points, the number of positions where the language tag of a token differs from
  the previous language-dependent token. Intra-word mixes also count as switches in manual
  annotation.

## Metrics

| Metric | Formula | What it measures | Why it is used here |
| :-- | :-- | :-- | :-- |
| **Switch points (P)** | count of adjacent language changes | How fragmented the sentence is. | Gives the token positions where the language changes, which is where to look in model internals (e.g. logit lens at the switch token). |
| **Switch density (f_p)** | P / N, in [0, 1) | Switching normalised by length. | Compares sentences of different lengths; high values flag rapid alternation. |
| **Non-dominant fraction (f_m)** | (N − max(t_Li)) / N | Share of tokens not in the dominant language. | A continuous target for probes asking whether a model tracks the Matrix Language frame. |
| **CMI v1** (Das & Gambäck, 2014) | 100 × (1 − max(t_Li) / N); 0 if N = 0 | Vocabulary mix only. | Baseline: it ignores word order, so a sentence with *En En Hi Hi* scores the same as *En Hi En Hi*. |
| **CMI v2 / C_u** (Gambäck & Das, 2016) | 100 × (N − max(t_Li) + P) / (2N) | Equal-weight combination of f_m and f_p. | Separates sentences with the same vocabulary ratio but different switching, which is what distinguishes structural violations from plain borrowing. |
| **M-Index** | (1 − Σ p_j²) / ((k − 1) · Σ p_j²), with p_j the share of language j and k the number of languages | How evenly languages are distributed (Gini–Simpson based). | Continuous label for visualising how mixed a sentence is. |

Monolingual sentences score 0 on P, f_p, f_m, CMI v1, CMI v2 and M-Index.

### Corpus-level index (Gambäck & Das, 2016)

The paper also defines a corpus-level score C_c that combines the average C_u, whether the
dominant language changes from one utterance to the next (δ), and the share of utterances that
contain any switching (S). It needs sentences in their natural order, which a set of independent
Wikipedia sentences does not have, so it is not computed for this dataset.

## Implementation decisions

1. **Tokenisation:** whitespace split.
2. **Language tagging** (heuristic, in the absence of gold word-level tags):
   - a token containing characters from the language's Unicode block → Indic (native script);
   - a small list of English function words (*the, a, is, of, ...*) → English;
   - a small list of Hindi function words (*ki, ke, ka, ko, ne, se, mein, par, hai, ...*) → Indic;
   - otherwise English if the word is in the NLTK English word list, Indic if it appears in the
     romanized side of the Filtered Dakshina data for that language;
   - words found in both lists, and unknown Latin-script words, default to English.
3. **Language-independent tokens:** punctuation-only tokens and numbers are removed before counting
   (*u*). Named entities and acronyms are **not** detected automatically, so they are counted as
   language tokens; the manual annotation scheme does separate them.
4. **Edge case:** if N = 0, every metric is 0.

## Caveats

- Native-script tokens and romanized Indic tokens get different tags (`L_INDIC_NATIVE` vs
  `L_INDIC_ROMAN`), so a sentence that mixes scripts for the *same* language will register switch
  points. Interpret the mixed-script column with this in mind.
- Dictionary-based tagging confuses romanized Indic words that are also English words
  (e.g. *is*, *ban*, or *the*, which is also romanized Hindi for "were"). The English default for collisions
  inflates English counts.
- The Hindi function-word list is applied to all six languages.
- For research claims, prefer gold word-level language tags from human annotation (see
  [`annotation_guidelines.md`](annotation_guidelines.md)) over these automatic estimates.

## References

- Das, Amitava and Björn Gambäck. 2014. Identifying Languages at the Word Level in Code-Mixed
  Indian Social Media Text. *Proceedings of ICON 2014*.
- Gambäck, Björn and Amitava Das. 2016. Comparing the Level of Code-Switching in Corpora.
  *Proceedings of LREC 2016*.
