# Human annotation guidelines

These are the guidelines written for native bilingual speakers to verify the generated
code-mixed sentences. They were written for Hindi–English; the same checklist applies to the other
five language pairs with the language names swapped. Human labels are **not** included in the
current release.

Definitions of every term used below are in [`linguistic_framework.md`](linguistic_framework.md).

---

## Who annotates

Proficient, native bilingual speakers of the Indic language and English who live in, or know well,
the region where the language is spoken.

## Objective

Manually verify rows of synthetically generated code-mixed text. Each row contains monolingual
baselines, the code-mixed variants and five grammatical-violation variants. Evaluate semantic
consistency, structural properties and grammatical violations.

You do **not** need to evaluate the monolingual native-script sentence or its romanization (these
come from the human-made Dakshina dataset). Focus on the English translation and the code-mixed
variants.

## Core concepts to apply

1. **Matrix and Embedded Language.** The ML supplies grammar and word order; the EL supplies
   inserted words or phrases.
2. **Borrowing versus true code-mixing.** Single foreign words that take host-language grammar are
   borrowings. True code-mixing involves multiword fragments that keep their own grammar. Expect
   more mixed constituents (an English word inside Indic morphology) than EL islands (complete
   English phrases).
3. **Intra-word mixing (split tags, after Gambäck & Das):**
   - `en+hi_suffix`: English root + Hindi suffix (*drive-kar*, *pass-karvana*)
   - `hi+en_suffix`: Hindi root + English suffix (*ladka-ish*, *jhol-ing*)
   - `en+hi_compound`: hybrid compound (*chai-break*, *time-pass*)

   Every intra-word mix counts as a switch point.
4. **Token classes.**
   - *Ambiguous tokens:* tag a token as ambiguous only if it is phonetically and orthographically
     valid in both English and romanized Indic **and** context makes it impossible to assign. Count
     it in sentence length but do not assign it to either language.
   - *Special tokens:* isolate and tag named entities, universal tokens (punctuation, emoji) and
     acronyms/abbreviations. These are language-independent (*u*).
   - *Numerals:* must be written in international (Latin) digits.
5. **Localized knowledge versus general competence.** Localized: regional slang, idioms or cultural
   references only people from that region would understand. General: anything a proficient
   speaker of both languages would understand.
6. **Syntactic variety.** Classify the constrained sentence as Declarative, Interrogative or
   Imperative.

## Checklist (per row)

### Part A — row-level consistency

- **Semantic consistency:** is the core meaning the same across the English translation, the
  code-mixed sentences and all five violation sentences?
- **English translation quality:** is the English sentence an accurate translation?
- **Topic stability:** does mixing happen without a change of topic or situation?
- **Numeral format:** are all numerals in international format?
- **Named entities present?** List them.
- **Acronyms/abbreviations present?** List them.
- **Knowledge requirement:** localized or general?

### Part B — grammatically constrained (naturalistic) sentence

- **Strict base grammar:** does the grammar of the main clause determine the language of the
  sentence?
- **Conversational naturalness:** does it sound like real colloquial speech? (The generation is
  model-based, so this needs independent human judgment.)
- **Syntactic variety class:** Declarative, Interrogative or Imperative.

### Part C — each of the five violation sentences

- **Violation accuracy:** does it commit the violation it is labelled with (MOP, early system
  morpheme, SMP, Equivalence Constraint, hybrid)?
- **No word salad:** is it a targeted grammatical failure rather than a random scramble? It must
  stay readable.
- **No EL-island "save":** did the model avoid fixing the friction with a complete English phrase?
- **Conversational plausibility:** despite the violation, could it pass as a slip a bilingual might
  make in fast speech?
- **Semantic consistency:** is the core meaning kept?

### Part D — structural measures (per sentence)

- Matrix Language, Embedded Language.
- **Switch points:** exact number of language alternations, including intra-word switches.
- **Sub-clause insertions:** confirm the mixing uses small units (single words or short phrases).

## Output format

```
Row ID: [ID]

1. General row verification
   Semantics_Maintained:            [Yes / No]
   Valid_English_Translation:       [Yes / No]
   Numerals_International:          [Yes / No / N/A]
   Topic_Stability_Maintained:      [Yes / No]
   Named_Entities_Present:          [list or None]
   Acronyms_Abbreviations_Present:  [list or None]
   Knowledge_Requirement:           [Localized / General]

2. Grammatically constrained sentence
   Conversational_Naturalness_Score: [High / Medium / Low]
   Strict_Base_Grammar_Followed:     [Yes / No]
   Syntactic_Variety_Class:          [Declarative / Interrogative / Imperative]
   Matrix_Language:                  [Hindi / English]
   Embedded_Language:                [English / Hindi]
   Switch_Point_Count:               [integer]
   Intra_Word_Tags:                  [e.g. en+hi_suffix, or None]
   Ambiguous_Tokens_Present:         [list or None]

3. Violation sentences (repeat for types 1 to 5)
   Violation_Type_Attempted:     [e.g. Type 1 MOP]
   Violation_Accurate:           [Yes / No]
   Is_Random_Word_Salad:         [Yes / No]   (target: No)
   Contains_EL_Island_Save:      [Yes / No]   (target: No)
   Conversational_Plausibility:  [High / Medium / Low]
   Semantics_Maintained:         [Yes / No]
   Matrix_Language:              [Hindi / English]
   Embedded_Language:            [English / Hindi]
   Switch_Point_Count:           [integer]
   Intra_Word_Tags:              [list or None]

4. Annotator notes (optional)
   Comments: [phonetics, unusual word choices, special handling of acronyms, etc.]
```

Naturalness scale:

- **High:** "I have heard this exact phrasing in real life, or I would naturally say it."
- **Medium:** "I wouldn't say this, but I would immediately understand a bilingual friend who did."
- **Low:** "This sounds robotic, alien or jarring to a native bilingual speaker."

## Sampling plan (per language, 200 rows, 3 annotators)

- **Overlap set (50 rows):** randomly sampled; all three annotators label the same rows
  independently. Used for inter-annotator agreement.
- **Unique set (150 rows):** split equally, 50 rows per annotator.
- **Workload:** 100 rows per annotator, about 14–15 rows per day over 7 days.

## Reducing fatigue

- Do not annotate more than 15–20 rows in one sitting; keep sessions to 45–60 minutes.
- Consider annotating **column by column** (e.g. all "constrained" sentences in today's batch, then
  all Type 1 MOP sentences) instead of row by row, to avoid switching between rules.
- Use a spreadsheet with dropdowns for all Yes/No and High/Medium/Low fields; type only lists and
  notes.

## Agreement and dispute resolution

- **Metric:** Fleiss' kappa over the 50-row overlap set, on the core categorical fields. Target
  κ ≥ 0.61 (substantial agreement).
- **Phase 1 (days 1–4):** annotate the 50 shared rows independently, without discussion.
- **Phase 2:** majority vote becomes the gold label for binary fields (2 of 3 wins).
- **Phase 3 (day 5):** one adjudication meeting, only for three-way disagreements or structural
  disagreements (e.g. which language is the ML). Decide using the definitions; if no consensus
  within 3 minutes, the lead researcher breaks the tie.
- **Phase 4 (days 6–7):** annotate the 50 unique rows.
