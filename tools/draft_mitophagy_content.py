# EOS Spark → Content: The Mitochondrial Switch in Muscle Stem Cells
# Deep dive from Ember digest spark #1 (2026-08-08)
# Primary sources verified 2026-08-08:
#   Hong et al. Cell Stem Cell 2022 (PMID 35998641, doi 10.1016/j.stem.2022.07.009) — core paper
#   Garcia-Prat et al. Nature 2016 (PMID 26738589, doi 10.1038/nature16187) — autophagy/senescence
#   Wang et al. 2025 review (PMID 40721743) — mitochondrial QC in aging muscle regeneration
#   Luan et al. Sci Transl Med 2021 (PMID 33827972) — UA mitophagy in muscular dystrophy model
#   UA human RCT: 35584623 (2022, muscle strength/mitochondrial health)
# NOTE: Ember's ScienceDaily link (260803011245) 404s; the 2022 Cell Stem Cell paper is the real source.

import grapheme

thread = [
"""Your muscles keep a secret stem-cell population. They sit quiet for years, waiting to repair damage. With age, they stop waking up.

New science found the switch that ages them. And it can be flipped back. 🧵""",

"""The cells: satellite cells. Resident muscle stem cells that expand after injury or hard training to rebuild tissue.

In old muscles, they fail to activate. Injuries heal slower. This is part of why muscle loss compounds with age.""",

"""The 2022 finding (Cell Stem Cell): in aged satellite cells, mitochondrial fission slows down. The energy network stops remodeling.

Result: broken electron transport, inefficient energy, oxidative stress. The cells go from 'ready to repair' to 'can't be bothered.'""",

"""Here's the part that matters: it's reversible.

In the lab, restoring mitochondrial dynamics (or directly boosting mitophagy) brought aged satellite cells back to full regenerative function. Same lineage of work showed restoring autophagy wakes up geriatric stem cells (Nature 2016).""",

"""What this means in practice:
- A mechanism, not a pill. The interventions are genetic, in mice.
- It tells us WHERE to look: mitochondrial quality control in muscle stem cells.
- Mitophagy supporters (exercise, urolithin A, fasting) work on this axis.""" ,

"""The honest version: no supplement has yet been proven to restore satellite cell regeneration in humans. What IS proven: the mechanism exists, it's age-driven, and it responds to intervention in animals.

Exercise is the strongest human lever.

How do you protect muscle as you age?""",
]

for i, p in enumerate(thread, 1):
    n = sum(1 for _ in grapheme.graphemes(p))
    flag = "✓" if n <= 300 else "✗ OVER"
    print(f"Post {i}: {n}/300 {flag}")
    print()
