# Wiki concept draft: the liver as a clearance organ for amyloid and LDL

Drafted 2026-11-07 from Ember digest item 2. **Not landed.** Per the standing flag, everything in `_drafts/sparks/` is unapproved and outside wiki ingest scope.

## Landing target

- Page: `Wiki/concepts/liver-systemic-clearance.md`
- Type: `concept`
- Tags: `[metabolism, biomarker, verification]` (all already in the taxonomy; no SCHEMA edit needed)
- Outbound links: `[[evidence-standards]]`, `[[evidence-confidence-scorecard]]`, `[[heart-rate-variability]]` is not relevant here, so the second and third links are the two methodology pages plus a link to the future piece if one is written.

## Frontmatter to use on landing

```yaml
---
title: Liver systemic clearance (amyloid-beta and LDL)
created: 2026-11-07
updated: 2026-11-07
type: concept
tags: [metabolism, biomarker, verification]
sources: [eos-research/research/_drafts/sparks/2026-11-07-ember-digest.md]
confidence: low
---
```

## Proposed body

The liver is usually discussed in this community as a site of injury: fatty liver, enzymes, hepatic fat fraction. It is also a clearance organ, and two of the things it clears are the ones members track most, circulating amyloid-beta and LDL cholesterol.

The mechanism is structural. Liver sinusoidal endothelial cells (LSECs) form the wall between blood and hepatocytes, and that wall is perforated by fenestrae, pores far larger than an LDL particle. Large macromolecules pass through those pores into the space of Disse, where hepatocytes can take them up. With age the pores are lost, a process called pseudocapillarization, and the wall becomes continuous.

Amyloid-beta depends on that route. Most circulating amyloid-beta is bound to triglyceride-rich lipoproteins larger than 50 nm, which cannot cross an intact endothelial wall. Defenestration therefore reduces hepatic amyloid clearance even when hepatocytes themselves are healthy.

A 2026 study in aged rats tested the reverse direction. Two weeks of cinaciguat, a soluble guanylate cyclase activator, restored fenestration. Plasma amyloid-beta 40 halved, returning to concentrations measured in young rats. LDL also fell back, despite LDL particles being small enough (20 to 30 nm) to cross a defenestrated barrier, which is why the authors went looking for a second mechanism.

That second mechanism is paracrine. Aged LSECs synthesize heparin-binding EGF-like growth factor (HB-EGF) but do not secrete it. Without the secreted signal, hepatocytes lose surface LDL receptor and LRP-1 expression and stop taking up both cargoes. Cinaciguat restored secretion, and hepatocyte uptake function returned.

## What this does and does not establish

Establishes: an endothelial gate controls hepatic clearance of two circulating species that matter clinically, and the gate is pharmacologically reopenable in aged animals.

Does not establish: anything in humans. The work is in rats, with a drug, over two weeks. Cinaciguat is an investigational soluble guanylate cyclase activator and not an approved therapy. The amyloid measured is plasma amyloid-beta 40, not brain plaque, and the relationship between peripheral amyloid clearance and cerebral amyloid pathology in humans remains an open question.

Also unmeasured: whether chronic activation of that pathway is tolerable, and whether restoring fenestration in an aged human liver improves any hard outcome rather than a plasma marker.

## Why this belongs in the wiki rather than a channel

The finding is genuinely interesting and has no member action attached to it: nobody can obtain cinaciguat, and "protect your liver" is not a new recommendation. As a concept page it stays available for the next time a piece touches hepatic clearance, metabolic health, or peripheral amyloid handling, and it keeps the distinction between a plasma marker and a brain outcome visible for whoever writes that piece.

Related existing pages: `[[evidence-standards]]` for why this scores low confidence despite being a clean experiment, `[[evidence-confidence-scorecard]]` for the animal-only penalty.

## Landing steps (do not execute until approved)

1. Confirm no tag outside the taxonomy is needed (currently satisfied).
2. Create `Wiki/concepts/liver-systemic-clearance.md` with the body above and at least two wikilinks.
3. Add the index line under `## Concepts` in `Wiki/index.md` and bump the page count and last-updated line.
4. Append the action to `Wiki/log.md`.
5. Do not publish any channel post derived from it without a separate approval.

## Source

De Leve SJ, Wang X, Alavifard H, Dara L, DeLeve LD. Reversing liver sinusoidal endothelial aging restores clearance of amyloid-beta and LDL. Journal of Biological Chemistry. 2026. PMID 42800673. doi 10.1016/j.jbc.2026.113608. Open access, PMC13720804. Division of Gastrointestinal and Liver Diseases, Keck School of Medicine.
