# Wiki draft (NOT landed): concepts/slow-wave-sleep.md

Status: prepared 2026-09-21, deliberately not written into the Wiki yet.
Why held: the weekly distillation of 2026-09-20 carries a standing flag that all `_drafts/sparks/` material is unapproved and outside wiki ingest scope until Monty signs off. This page is derived from the 19 Sep item and the 15 Aug development, so it waits with them.
To land: perform the four steps in the appendix below.

---
title: Slow-Wave Sleep and Stimulation Timing
created: 2026-09-21
updated: 2026-09-21
type: concept
tags: [sleep, recovery]
sources: ["PubMed: Sharon 2026 (PMID 42728376)", "PubMed: Rouast 2026 (PMID 42491684)", "PubMed: Mander 2015 (PMID 26030850)", "PubMed: NeuroImage 2025 (PMID 41110657)", "PubMed: J Neural Eng 2026 (PMID 41894824)", "PubMed: Sleep 2026 (PMID 41593748)", "PubMed: Xie 2013 (PMID 24136970)", "PubMed: Fultz 2019 (PMID 31672896)", "PubMed: Nedergaard 2026 (PMID 42166599)", "eos-research research/_drafts/sparks/2026-08-15-slow-wave-sleep-glymphatic.md"]
confidence: medium
---

# Slow-Wave Sleep and Stimulation Timing

Deep sleep produces slow waves, roughly 0.5 to 4 Hz, that propagate across the cortex rather than oscillating in place. That propagation, and what happens to it, is the subject of the most interesting recent human work on sleep and memory. This page covers the two distinct claims that get blended together in popular coverage (clearance versus consolidation), and the timing dependence that determines whether sleep stimulation helps or harms.

## Why it matters

- Deep sleep is the recovery stage EOS members most often try to change, through timing, temperature, alcohol avoidance, and increasingly through consumer devices that play sounds during sleep.
- Population coverage of this field usually merges two different mechanisms, glymphatic clearance and memory consolidation, into one claim about "brain cleaning." They have different evidence strengths and should be stated separately.
- The practical question for a member is narrow and answerable: does sleep stimulation help, and if so under what conditions? The answer turns out to be about timing rather than dose.

## What the evidence shows

### Traveling propagation and memory: association, reasonably strong

Frontal tau pathology in humans is associated with slow waves losing their en masse unity and their cortical travel during non-REM sleep, and with impaired overnight memory retention. Established first with tau PET imaging, then replicated and extended using CSF Alzheimer's markers in an independent clinical cohort. The affected events are described in the paper as "lonely," nontraveling slow waves. ^[Sharon 2026]

The direction matters: tau is the antecedent, wave disruption the consequence. The same lab established the template a decade earlier with a different protein, where medial prefrontal amyloid correlated with impaired slow wave generation and the memory effect ran through the wave disruption rather than directly through the protein. ^[Mander 2015]

Both are associations in humans. Neither shows that protecting slow waves prevents pathology.

### Clearance: proposed, not established

The widely repeated claim that deep sleep flushes the brain rests on a mice study showing interstitial space widening about 60 percent during sleep with faster amyloid-beta clearance, on human imaging showing coupled neural, hemodynamic and CSF waves, and on a 2026 perspective by the system's discoverer proposing that disrupted sleep rhythms impair amyloid and tau clearance. That last step is a proposal by the field's founder, not a demonstrated human outcome. ^[Xie 2013, Fultz 2019, Nedergaard 2026]

EOS treated the clearance mechanism as real but the dementia link as proposed in its August 2026 thread. This page keeps that split rather than collapsing it.

### Stimulation timing decides the sign of the effect

This is the most useful and least covered part.

- Random, unpaced auditory stimulation during an afternoon nap reduced slow-wave sleep, decreased the slow-wave count, and shortened slow-wave traveling trajectories (less reach, reduced spatial spread, particularly frontal). Those disruptions predicted impaired declarative recall. ^[Rouast 2026]
- Phase-locked stimulation, delivered at a selected point in the slow oscillation cycle, is designed to enhance slow waves, and timing precision has a measurable payoff: slow wave activity rose about 19 percent when tones were locked to brain phase alone, and about 32 percent when brain and heart rate phases were combined. ^[Sleep 2026]
- The same technology at a different phase can reverse the effect. In 16 healthy adults, stimulation at the slow oscillation up-state enhanced slow wave activity with little phase dependency, but temporally coordinated spindle activity emerged only for peak and rising phases; trough stimulation delayed spindle activity and the falling phase produced no enhancement. ^[NeuroImage 2025]
- In a mouse study using ultrasound (different modality, different species), delivery at the slow oscillation up-state during NREM reduced NREM-specific activity and significantly weakened spatial and fear memory, while delivery at the REM theta peak enhanced activity and significantly improved spatial memory. ^[J Neural Eng 2026]

Same acoustic or stimulation dose, opposite outcome, dependent on phase. The active research problem in the field is timing precision, not intensity. ^[Sleep 2026]

## What we don't know

- No human trial links deeper or better-consolidated sleep to dementia incidence, diagnosis, or function. The measurable endpoints so far are overnight memory measures.
- Consumer sleep audio devices are not the stimulation used in these studies. Whether a device measures phase, or guesses at it, is usually not disclosed.
- The tau and amyloid findings are associational and cross-sectional in design. Organizing a causal story around them is not yet supported.
- Effects of phase-locked stimulation vary considerably between individuals, and predictors of response are not established. ^[NeuroImage 2025]

## Community use

- Track the trend, not a single night. Deep sleep and slow-wave measures fluctuate enough that one bad reading means little, the same rule that applies to [[heart-rate-variability]].
- Fragmentation late in the night is the most defensible target, since it truncates the deeper cycles.
- For sleep audio devices, the question to ask the vendor is the timing logic: does the device detect the slow oscillation phase, or play on a timer? Unpaced playback is the version the evidence treats as disruptive.
- Treat claims that a device prevents cognitive decline as unsupported. Nothing has tested that endpoint.

## Related

[[heart-rate-variability]] (the recovery metric members track alongside sleep), [[evidence-standards]] (how this page separates association from proposed mechanism from demonstrated outcome), [[time-restricted-eating]] (another case where the popular claim outruns the trial evidence).

---

## Appendix: landing steps

1. Add `sleep` to the SCHEMA.md tag taxonomy, under the `topic` group (current group: metabolism, nutrition, recovery, biomarker). Rule: add the tag before using it.
2. Create `Wiki/concepts/slow-wave-sleep.md` from the frontmatter and body above (strip this appendix).
3. Update `Wiki/index.md`: add under Concepts the line `- [[slow-wave-sleep]] — slow waves, traveling propagation, and why stimulation timing decides the effect`, and change the header line to `Last updated: 2026-09-21 | Total pages: 15`. Local note: the em dash in that line matches the existing format of every other Concepts entry in index.md. If the zero-em-dash house rule also covers wiki housekeeping text, swap it for a colon.
4. Append to `Wiki/log.md`:

```
## [2026-09-21] create | slow-wave-sleep

- concepts/slow-wave-sleep.md created, sourced from published primaries (Sharon 2026, Rouast 2026, Mander 2015, NeuroImage 2025, J Neural Eng 2026, Sleep 2026, plus the 2013/2019 clearance set and the Nedergaard perspective)
- Added `sleep` to the SCHEMA topic taxonomy before use
- Confidence medium: the tau and amyloid findings are observational; the clearance arm remains proposed; the stimulation timing evidence is experimental and small
- Keeps the clearance (proposed) and consolidation (association) mechanisms on separate lines rather than merged, matching the 15 Aug thread treatment
```

Note for landing: the Obsidian vault is outside the eos-research repo, so no commit is involved. The 15 Aug and 19 Sep spark drafts remain unapproved and stay out of the wiki until Monty approves them, which is why this page is drafted rather than landed.
