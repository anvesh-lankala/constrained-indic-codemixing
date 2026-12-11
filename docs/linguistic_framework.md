# Linguistic framework and glossary

This document defines the linguistic terms and theories used to build and label
`Constrained_Indic_Codemixing`. It explains why the "grammatically constrained" column is
expected to be well-formed and why each "grammatical violation" column is expected to be
ill-formed in a specific way.

Sources: Myers-Scotton (1993, 2002, 2005), Poplack (1980, 2015), Muysken (2000), Pierson (2017),
Das & Gambäck (2014), Gambäck & Das (2016), Harya (2018), Gupta et al. (2026). Full references are
at the end.

---

## 1. Basic terms

| Term | Definition used in this dataset |
| :-- | :-- |
| **Code** | Any language or language variety a speaker can choose (a neutral term that avoids deciding what is a "language" and what is a "dialect"). |
| **Code-switching** | Alternating between languages **across** sentence or clause boundaries (inter-sentential), often deliberately and for a reason such as a change of topic, listener or situation. |
| **Code-mixing** | Using material from two languages **inside one sentence** (intra-sentential), usually without a change of topic or situation and often habitually. This is the phenomenon studied here. |
| **Intra-word mixing** | Mixing inside one word, e.g. an English root with an Indic suffix: *meeting-on*, *file-ko*, *review-kiya*. Tagged as `en+hi_suffix`, `hi+en_suffix` or `en+hi_compound` following Gambäck & Das. |
| **Tag switching** | Inserting a short tag or filler from the other language (e.g. *you know*, *right?*) into an otherwise monolingual sentence. |
| **Borrowing (lexical borrowing)** | Inserting a single word from another language that takes on the grammar of the host language. |
| **Established loanword** | A borrowed word that is widespread, recurrent and used even by monolinguals (*bus*, *doctor*, *school*, *phone*). |
| **Nonce borrowing** | A one-off single-word insertion by a bilingual that still behaves grammatically like a host-language word (Poplack's Nonce Borrowing Hypothesis). |
| **Lone other-language item** | A single word from the other language. Poplack shows most of these behave like borrowings, not code-switches. |
| **Multiword fragment** | A stretch of several words in one language inside a sentence in the other. Poplack treats these as the clearest cases of true code-switching. |
| **Transliteration / romanization** | Writing a language in another script (here, Indic languages in the Latin alphabet) without translating it. |
| **Script mixing** | Writing different words of one sentence in different scripts, e.g. Indic words in Devanagari and English words in Latin script (`codemixed_unconstrained_script_mixed`). |

### Muysken's three types of intra-sentential mixing

| Type | Description |
| :-- | :-- |
| **Insertion** | Words or constituents from one language are inserted into a structure provided by the other. Constrained by the base (matrix) structure; closest to borrowing. This is the dominant pattern in this dataset. |
| **Alternation** | The speaker alternates between full structures from each language. Constrained by compatibility at the switch point; closest to code-switching. |
| **Congruent lexicalization** | Two languages share a grammatical structure that is filled with words from either. Typical of closely related languages or dialects. |

### Grammatical and contextual classifications (sociolinguistics)

- **Inter-sentential**, **intra-sentential** and **tag** switching (where the switch happens).
- **Situational** switching (the setting, participants or norms change) versus **metaphorical**
  switching (the topic, purpose or tone changes but the situation does not).
- Common motivations: lexical need, talking about a particular topic, quoting, emphasis,
  interjection, clarification, softening or strengthening a request, group identity and
  solidarity, prestige.

---

## 2. The Matrix Language Frame (MLF) model (Myers-Scotton)

The MLF model says code-mixing is **asymmetric**: one language builds the grammatical frame and the
other mostly contributes content words.

| Term | Definition |
| :-- | :-- |
| **Matrix Language (ML)** | The language that supplies the morphosyntactic frame of the clause: word order and the grammatical "glue" (case markers, agreement, tense). In every code-mixed column of this dataset the ML is meant to be the Indic language. |
| **Embedded Language (EL)** | The language whose material is inserted into the ML frame. Here, English. |
| **Mixed constituent** | A phrase containing material from both languages, e.g. an English noun with an Indic case marker (*budget ki*). |
| **EL island** | A phrase that is entirely, and grammatically, in the Embedded Language and sits inside the ML clause as one unit (*at the last minute*). EL islands are well-formed. |
| **Uniform Structure Principle (USP)** | A clause has one consistent abstract structure. In code-mixing, that structure comes from the ML; the two grammars are not blended inside one clause except inside an EL island. |
| **Morpheme-Order Principle (MOP)** | In mixed constituents, the surface order of words and morphemes follows the ML. For Indic MLs this means SOV order and postpositions (*table par*, not *on table*). |
| **System Morpheme Principle (SMP)** | All system morphemes that express grammatical relations outside their own phrase (late outsider morphemes, see below) must come from the ML. |
| **Structural economy** | Speakers prefer single EL content words wrapped in ML morphology over long EL islands, because this keeps one grammatical frame. Mixed constituents therefore outnumber EL islands in natural data. |
| **Classic vs composite code-switching** | Classic: one ML provides the whole frame. Composite: the frame itself shows influence from both languages (typical of language shift or attrition). The constrained column targets classic code-mixing. |

### The 4-M model of morpheme types

Myers-Scotton classifies morphemes by when they become active during speech production
(the "mental lexicon" stage versus the later "formulator" stage that assembles the clause).

| Morpheme type | Activated | Role | Examples | Can it come from the EL? |
| :-- | :-- | :-- | :-- | :-- |
| **Content morpheme** | Early (lexicon), directly chosen for meaning | Assigns or receives thematic roles | nouns, verbs, descriptive adjectives | **Yes**, freely |
| **Early system morpheme** | Early, together with its content head | Adds meaning to the head | determiners (*the*), plural *-s*, some particles | Sometimes |
| **Late bridge system morpheme** | Late (formulator) | Joins phrases into larger ones | possessive *of*, Hindi *ka/ki/ke* in some analyses | Rarely |
| **Late outsider system morpheme** | Late (formulator) | Depends on information outside its own phrase | subject–verb agreement, case markers, tense on the finite verb | **No**, must be ML |

Two related ideas:

- **Differential Access Hypothesis:** content and early system morphemes are accessed at the
  lexicon level; late system morphemes only become available when the clause is assembled. This is
  why late outsider morphemes anchor the ML frame.
- **EL Island Trigger Hypothesis:** if a speaker accesses an EL morpheme that breaks ML rules,
  they tend to finish the constituent entirely in the EL, creating an EL island that "saves" the
  grammar. The violation columns are told **not** to do this.

### Light-verb constructions

Indic languages integrate English verbs with a native **light verb** that carries tense and
agreement: Hindi *review **kiya***, Telugu *review **chesindi***, Tamil *review **seithathu***,
Kannada *review **maaditu***, Marathi *review **kela***, Bengali *review **koreche***.
Using a fully inflected English verb instead (*reviewed*) puts an English late outsider morpheme
(*-ed*) in charge of the Indic clause, which violates the SMP.

---

## 3. Poplack's constraints

| Term | Definition |
| :-- | :-- |
| **Equivalence Constraint (EC)** | Switches happen at points where the surface word order of the two languages is the same, so that each fragment is grammatical in its own language and nothing is lost or duplicated. |
| **Boundary rule / linear coherence** | The boundary between two fragments must fall between elements that are ordered the same way in both languages. |
| **Free Morpheme Constraint** | A switch cannot happen between a bound morpheme and its stem unless the stem has been phonologically integrated into the other language. |
| **Quantitative accountability** | Claims about code-switching should rest on counting all instances in a corpus, not on single invented or elicited examples. |
| **Internally generated code-switching** | Switching with no change of listener, situation or topic. |

Poplack's requirements for a code-switching dataset, and how this dataset addresses them:

1. **Multiword fragments, not just single words.** The violation prompts explicitly reject a single
   uninflected English noun as "unnaturalistic," and the metrics count switch points (P).
2. **The Equivalence Constraint.** The constrained column must obey it; violation type 4 breaks it
   on purpose.
3. **Monolingual benchmarks for the same content.** Every row includes the English translation,
   the native-script sentence and its romanization.
4. **Accountable counting.** Every row is processed the same way, and per-row characteristics are
   recorded.

---

## 4. What "grammatically constrained" means here

A sentence in `codemixed_grammatically_constrained` is generated to satisfy all of the following:

1. **One Matrix Language**, the Indic language, which supplies the full frame.
2. **MOP:** Indic word order (SOV) and postpositions are kept.
3. **SMP / 4-M:** the following are never switched to English: finite verbs (English verbs must go
   through an Indic light verb), coordinating conjunctions, determiners that break the Indic noun
   phrase, prepositions replacing Indic postpositions or case markers, and nested English
   sub-clauses.
4. **Equivalence Constraint:** switches only where Indic and English orders align.
5. **Allowed insertions:** content morphemes (nouns, verb roots, adjectives) and short,
   well-formed EL islands. English early system morphemes such as plural *-s* on an English noun
   are allowed when clause-level markers stay Indic (*Sabhi teachers ne meeting attend ki*).
6. **Limited switching:** 1 to 4 switch points (1 to 3 in some language prompts); no word-by-word
   alternation ("word salad").
7. **Meaning, topic and tone unchanged** from the source sentence.

## 5. The five grammatical violation types

Each violation column is generated to break **one** rule while keeping the sentence readable and
its meaning recoverable. EL islands, single-word borrowings and random scrambling are explicitly
not accepted as violations.

| Column | Violation | What is broken | Hindi illustration (from the prompt) |
| :-- | :-- | :-- | :-- |
| `codemixed_grammatical_violation_mop` | **Type 1, MOP** | Indic word order: English SVO order or English prepositions forced into the Indic frame. | *Ram khaya apple* (for *Ram ne apple khaya*) |
| `codemixed_grammatical_violation_early_morpheme` | **Type 2, early system morpheme** | An English determiner or plural marker that clashes with the Indic head, or double plural marking. | *The samiti ne...*, *ek computers*, *committees-ein* |
| `codemixed_grammatical_violation_smp` | **Type 3, SMP** | An English late outsider morpheme governs the clause: *-ed*, *-s* on an Indic root, or a fully inflected English verb where a light verb is required. | *Samiti ne budget reviewed* |
| `codemixed_grammatical_violation_equivalence` | **Type 4, Equivalence Constraint** | A switch at a point where the two word orders conflict, e.g. English *X of Y* inside the Indic genitive *Y ka X*. | *Kal samiksha of budget ki* |
| `codemixed_grammatical_violation_hybrid` | **Type 5, hybrid** | Two or more of types 1–4 in the same sentence; the exact combination is recorded in the characteristics file. | *Samiti reviewed budget ko yesterday* |

Things the prompts tell the model to avoid, with the reason:

- **EL island "save":** a complete English phrase such as *at the last minute* is grammatical
  under the MLF model, so it is not a violation.
- **Nonce borrowing:** a single uninflected English noun or bare verb root in an Indic frame is
  the most common natural pattern, so it is not a violation.
- **Word salad:** random token scrambling destroys meaning and does not isolate any rule.
- **Safe equivalence:** switching at a clause boundary where both orders align (e.g. before a
  relative clause) obeys the Equivalence Constraint.

## 6. Token categories used for metrics and annotation

| Category | Definition | Counted as language tokens? |
| :-- | :-- | :-- |
| Language-dependent token | A word that belongs to a specific language (Indic native script, Indic romanized, or English). | Yes |
| **Named entity (ne)** | Proper nouns: people, places, organisations. | No (language-independent, *u*) |
| **Universal token (univ)** | Punctuation, symbols, emoji. | No (*u*) |
| **Acronym / abbreviation (acro)** | *OMG*, *HEC*, *JU*. | No (*u*) |
| **Ambiguous token** | Valid in both English and romanized Indic, and context does not decide (e.g. *is*, *ban*). | Counted in length, not assigned to a language |
| **Numerals** | Written in international (Latin) digits in generated text. | Treated as *u* |

## 7. Language-pair notes

| Language | Family | ML word order | Case marking / postpositions | Light verb examples |
| :-- | :-- | :-- | :-- | :-- |
| Hindi (hi) | Indo-Aryan | SOV | separate postpositions: *ne, ko, ka/ki/ke, mein, se, par* | *karna, kiya* |
| Bengali (bn) | Indo-Aryan | SOV | suffixes and postpositions: *-er, -ke, -te* | *kora, koreche* |
| Marathi (mr) | Indo-Aryan | SOV | suffixes: *-cha/chi/che, -ne, -la* | *karne, kela, ghetla* |
| Tamil (ta) | Dravidian | SOV | agglutinative suffixes: *-ai, -ukku, -il* | *seyya, seithathu, panna* |
| Telugu (te) | Dravidian | SOV | agglutinative suffixes: *-ni/-nu, -ki, -lo* | *cheyyu, chesindi* |
| Kannada (kn) | Dravidian | SOV | agglutinative suffixes: *-annu, -ige, -inda* | *maadu, maaditu* |

Because Dravidian case markers are bound suffixes, many violations in ta/te/kn are intra-word
(an English stem with or without an Indic suffix), whereas Hindi violations more often involve
separate words.

---

## References

- Das, Amitava and Björn Gambäck. 2014. Identifying Languages at the Word Level in Code-Mixed
  Indian Social Media Text. *Proceedings of ICON 2014*.
- Gambäck, Björn and Amitava Das. 2016. Comparing the Level of Code-Switching in Corpora.
  *Proceedings of LREC 2016*.
- Gupta, Himanshu, Pratik Jayarao, Chaitanya Dwivedi and Neeraj Varshney. 2026. Code-Mixing and
  Code-Switching for Text in the LLM Era: A Playbook of Models, Data, Evaluation, and Open
  Problems. arXiv:2602.11181.
- Harya, Trisna Dinillah. 2018. Sociolinguistics (Code: Code Switching and Code Mixing).
  *LENTERA: Jurnal Ilmiah Kependidikan* 11: 87–98.
- Muysken, Pieter. 2000. *Bilingual Speech: A Typology of Code-Mixing*. Cambridge University Press.
- Myers-Scotton, Carol. 1993. *Duelling Languages: Grammatical Structure in Codeswitching*.
  Oxford: Clarendon Press.
- Myers-Scotton, Carol. 2002. *Contact Linguistics: Bilingual Encounters and Grammatical
  Outcomes*. Oxford University Press.
- Myers-Scotton, Carol. 2005. Uniform structure: Looking beyond the surface in explaining
  codeswitching. *Rivista di Linguistica* 17(1): 15–34.
- Pierson, Sofia Gottlieb. 2017. *Codeswitching in Hiaki Conversational Discourse: An Evaluation of
  Myers-Scotton's Matrix Language Frame Model*. Senior Honors Thesis, Oberlin College.
  https://digitalcommons.oberlin.edu/honors/194
- Poplack, Shana. 1980. Sometimes I'll start a sentence in Spanish y termino en español: toward a
  typology of code-switching. *Linguistics* 18(7–8): 581–618.
- Poplack, Shana. 2015. Code-switching (linguistic). In *International Encyclopedia of the Social &
  Behavioral Sciences*, 2nd edition. Elsevier.
- Pratapa, Adithya and Monojit Choudhury. 2021. Comparing Grammatical Theories of Code-Mixing.
  *Proceedings of the Seventh Workshop on Noisy User-generated Text (W-NUT 2021)*: 158–167.
