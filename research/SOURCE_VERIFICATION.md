# EOS Research Source Verification Gate

Every published brief must have a sidecar registry:

```text
research/<brief-slug>.sources.json
```

Each in-text citation used by the brief must have one registry record containing:

- `citation` — the rendered reference number, numbered by first appearance
- `reference_id` — the matching rendered bibliography anchor, such as `ref1`
- `doi` and/or `pmid`
- `evidence_level` — e.g. Human RCT, systematic review, preclinical
- `claims` — a reader-facing summary of the claim(s) that source supports
- `claim_ids` — the exact rendered `data-claim-id` values supported by the source
- `verification_note` — confirmation that the primary source was checked

## Funding provenance (required for new briefs from 2026-12-06)

A study is not weaker because a company paid for it, and it is not stronger because a company did not. It is weaker when the reader is not told. Every registry record carries:

- `funding` — the named funder(s), as stated in the paper. `"none declared"` and `"not stated"` are valid values and must not be guessed.
- `funder_role` — one of `designed_and_analysed`, `supplied_drug_only`, `funded_only`, `independent`, `mixed`, `not_stated`. The distinction is the point: a sponsor that supplied drug and took no part in conduct is a different claim from a sponsor that ran the statistics.
- `independence_check` — whether an independent replication existed at the time of writing: `yes_with_citation`, `no_known`, `conflicting`.
- `registry_country` — where the evidence came from: trial registry and country, or cohort country.

Rules:

1. **Label, do not exclude.** Excluding industry-funded work would remove almost every pivotal drug trial in existence, including the trials that define what tirzepatide and retatrutide actually do. The failure mode to avoid is uncited repetition of a sponsor's framing, not the existence of a sponsor.
2. **Name the role, not just the name.** "Funded by X" is weaker than "X supplied the drug and had no role in conduct" when that is what the paper says.
3. **Independent replication is the test.** Where the only evidence is a single sponsor-run trial, the sentence that uses it says so.
4. **`not stated` is an acceptable entry and an unacceptable silence.** If the funding statement is missing, record that. Do not leave the field out.

## Source geography (required for new briefs from 2026-12-06)

US and English-language literature over-represents US and English-language populations. Every brief records where its evidence came from, and says so when the body of evidence is single-country.

Search at minimum before concluding a literature is thin:

- WHO ICTRP, which consolidates registries worldwide
- EU Clinical Trials Register, plus national registers: ANZCTR, CTRI (India), jRCT (Japan), IRCT (Iran), ChiCTR (China), ISRCTN
- SciELO and J-STAGE for Latin American and Japanese journals
- medRxiv and Research Square for preprints, labelled as preprints
- Europe PMC with non-English queries where the topic is regional

A brief that says "no trials exist" must first say which registries were searched and in which languages.

## Regulatory status

Regulatory approval is reported as a fact and never used to close an argument. "FDA approved" and "not FDA approved" are both non-answers to whether something works, in opposite directions: the first imports a regulator's risk-benefit judgment into an efficacy claim, the second dismisses a compound by its paperwork. The evidence standard is identical either way.

## Field reports as a graded source (2026-12-06)

Monty's standard: evidence first, and some of that evidence is anecdotal. The published base is not a monolith, and it is not automatically superior.

A field report is admissible in a registry when it states:

- `agent` — what was taken or done, with dose or load and route
- `duration` — dates, not "a few weeks"
- `outcome` — what changed, measured where possible rather than remembered
- `confounders` — what else changed in the window: diet, sleep, training, other compounds, season, medication
- `reversal` — what happened on stopping, if anything
- `n` — one person, or a small set with the same protocol

It is cited as `evidence_level: "structured field report"` and can support exactly one kind of sentence: "this happened to this person or this group across this window". It cannot support prevalence, efficacy rates, safety rates, dosing recommendations, or causation. Those need the tiers above it.

Unstructured anecdote may appear as a lead that sent us looking. It does not appear in a registry.

The person keeping dates, doses and confounders is running the same design a trial runs, with less money and no control arm. That deserves a tier, not a tolerance.

## Required publication command

Run this before publishing, committing, or describing a brief as verified:

```bash
python tools/verify_brief.py research/<brief>.html research/<brief>.sources.json
```

The command fails closed on missing registry fields or identifiers, partial claim mappings, unlinked numeric superscripts, citation numbering that does not follow first appearance, duplicate DOI/PMID or reference IDs, uncatalogued bibliography entries, and mismatches between rendered references and the registry.

## What the gate does not replace

The tool validates coverage and source-to-claim traceability. It does not infer whether a study design supports the wording. The editor must read the primary abstract—and the full paper when the claim depends on methods, adherence, subgroup analyses, or outcomes not represented in the abstract.

## Recent literature rule

For recent-year sources, resolve the DOI or PMID and verify the primary abstract before publication. Record that review in `verification_note`. If the interpretation is ambiguous, narrow the claim or escalate it for editorial review.
