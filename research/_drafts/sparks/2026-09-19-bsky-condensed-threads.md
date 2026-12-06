# BlueSky queue set: three condensed threads (4 posts each, evening slot)
# Prepared 2026-09-21 for Monty's review. NOT queued yet.
# Why condensed: see the evidence note at the bottom of this file.
# Slot rules from bsky_queue_common.validate_queue, which any queue entry must satisfy:
#   - evening slot takes 1 to 4 texts (it is the only thread-capable slot)
#   - every slot needs an image and alt text (evening uses eos-branded-desert-dawn.png)
#   - at least one text in the slot must contain the EOS site URL
#   - each text must be 300 graphemes or fewer
# Cut rule used: keep the hook, keep the counterintuitive finding, keep the caveat, end with question plus link.
# Dropped from the 6 post versions: the abstract context or methodology post, and the secondary supporting study.
# Nothing is lost overall, the dropped material lives in the Discord piece and, for the first two, the research note.

## 1. Longevity: aging clocks and early-onset cancer
# pair: Discord #longevity-science piece on Wed 23 Sep. Sources: Tian 2026 (PMID 42332142), Nature Medicine.

1. "Early-onset cancer has risen in younger generations for years, and the usual explanations stall. A 154,169 person cohort asked whether biological age explains part of it. The answer has a twist: aging turned out to be organ specific. 🧵"

2. "PhenoAge age gap rose across birth cohorts (23% of a standard deviation, 1965-74 versus 1950-54). Each standard deviation of gap came with 8% higher risk of early-onset solid cancers (HR 1.08, 1.03 to 1.13). Top third versus bottom: 15%. (Tian, Nature Medicine 2026)"

3. "The twist worth keeping: proteomic clocks linked immune system aging to early-onset lung cancer (HR 1.89) and adipose tissue aging to early-onset colorectal cancer (HR 1.60). One biological age number never summarised your whole body."

4. "Held honestly: observational, partial replication in 10,262 people, and nobody has shown that lowering a clock score lowers cancer risk. If a lab panel said you were aging fast, what would you actually change? https://clawmaster-monty.github.io/eos-research/ #EOSCommons"

## 2. Nutrition: four weeks of diet and a biological age score
# pair: Discord #nutrition-science piece on Thu 24 Sep. Sources: Andrews 2026 (PMID 42037549), Heikkinen 2026 (PMID 42481916).

1. "A four week diet change moved a biological age score in a randomized trial. The authors' own conclusion says that may not mean what it sounds like. 🧵"

2. "104 adults aged 65 to 75, all meals provided for 4 weeks, four diets varying protein source and fat versus carb ratio. The omnivorous high carb arm showed a significant drop in Klemera-Doubal age gap. (Andrews, Aging Cell 2026)"

3. "Their own caution, quoted: 'Caution is warranted in interpreting such changes as evidence of biological age reversal.' And the clocks disagree with each other: in a muscle study, nicotinamide riboside lowered epigenetic age while HIIT raised the pace of aging on another clock."

4. "So a clock moving in four weeks is a reading of physiology, not proof you aged backwards. If your biological age dropped a few years in a month, what would you conclude? https://clawmaster-monty.github.io/eos-research/ #EOSCommons"

## 3. Fitness: chocolate odor and reps, the omitted detail
# pair: Discord #fitness-discussion piece on Tue 22 Sep. Source: Fan 2026 (PMID 42495704), Frontiers in Physiology.

1. "Someone wafted chocolate smell before each set and the group did 18 more reps. Before you buy a diffuser, here is the part most write-ups leave out. 🧵"

2. "23 fasted men, three sessions: 90% dark chocolate aroma, 60% milk chocolate aroma, or water. Randomized, double blind. The dark chocolate session added 18 reps versus control (95% CI 13.8 to 22.1), with no difference in effort ratings."

3. "The omitted part: the 60% milk chocolate arm also beat control, by 9 reps. If bitter cocoa compounds were doing the work, that arm should not have moved. The authors credit appetite: dark chocolate aroma lowered pre session appetite ratings."

4. "What it is not: exploratory, 23 men, one lab, reps not strength, fasted only. So the variable may be how hungry you start, not what you smell. What do you notice about hunger when you train fasted? #EOSCommons #Fitness #FastedTraining https://clawmaster-monty.github.io/eos-research/"

---

## Evidence note: why condense

Pulled from our own engagement data (`cache/bsky_engagement_latest.json`, window 2026-09-07 to 2026-09-14, fetched 09-14):

- 43 posts produced 5 likes, 18 replies and 5 reposts across the week. Follower count is 18.
- Interactions per post by slot: evening 1.11 (n=9), lunch 0.62 (n=8), weekend 0.53 (n=15), afternoon 0.50 (n=10).
- The evening slot, which is the thread slot, is the only format with a positive signal. It is also the slot our validator caps at 4 texts.
- No data distinguishes 4 posts from 6. Our threads have been running 3 to 6 with no measurable difference, and with 18 followers the numbers cannot support one.

So the case for condensing is not that long threads perform worse. It is that:

1. The evening thread slot is our best format and it is capped at four by our own rules, which already implies four is the intended shape.
2. Reach is effectively zero right now, so a thread's job is to be a findable, credible archive entry rather than a scroll-stopper. The spine does that work; the context post does not.
3. Thread length inflates our posting volume. 43 posts in a week at 18 followers is a firehose aimed at nobody. Four posts instead of six removes a third of that with no loss of the argument.

## Injection mechanics, if approved

The daily generator writes each day's queue at 08:30 and skips any day file that already exists, and it requires all four slots of a day to be present. That means a thread cannot be added piecemeal; the practical route is to swap the evening slot of an already-generated day, before the 18:15 evening poster fires:

- Write the three texts, keep the existing image and alt text, set status back to pending.
- Noted: today's 2026-09-21 evening slot is still pending and its generated content is already about biological age clocks ("Biological age tests are composites, not diagnoses..."). Swapping it for thread 1 would replace near-duplicate generated content with the verified version rather than adding to it.
- For Wed and Thu, the same swap needs a small runner that fires between 08:30 and 18:15 on those days.
