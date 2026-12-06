# Spark to Content: The Eight-Year Signal

Developed 2026-11-14 from Ember digest item 3 (2026-11-07), previously held as a truth note. Develop, not debunk. Status: draft, not posted, awaiting Monty approval.

## Fit

- Pillar: Longevity. Channel `#longevity-science` (1523390039424237568).
- BlueSky: evening thread (desert dawn) as the primary surface. The hook is a correction of a number, which reads better as a thread than as a single post.
- Not Nutrition, despite the weight subject. The piece is about cognitive trajectory over years, which is the Longevity question. Nutrition is the second-best fit and would work if the channel is full.
- Sequencing: the 11-14 Saturday wildcard in `#general-chat` covered GLP-1 withdrawal and weight regain. Adjacent subject, different question (regain versus cognition), different channel. Acceptable, but do not run a second weight focused item before the end of November.
- No prior BMI coverage in the vault. `grep` for body mass index and BMI across `EOS Commons/` returns the Retatrutide Deep Dive (BMI entry criteria), the 2026-10-17 digest drafts, and the wiki log. No published piece.

## Verification note

Both primaries fetched fresh on 2026-11-14 via NCBI E-utilities `efetch` (abstracts) and Europe PMC `fullTextXML` (open access full text for the lag table, subgroup table and limitations).

**Primary 1.** Xu Q, Sung MH, Chen Z, Rajbhandari-Thapa J, Adams GB, Khan MM, Shen Y, Song X, Song X, Song S. Association between cumulative average BMI and cognitive decline: a 24-year cohort study. Journal of Neurology. 2026 Feb 27;273(2):166. PMID 41758252. doi 10.1007/s00415-026-13696-2. Open access, PMC12948888.

Confirmed from the paper, not from ScienceDaily:

- Sample 8,252 cognitively healthy participants. Mean age 59.0 (SD 5.6). 58.2 percent women. Mean follow-up 17.5 years (SD 7.0). Health and Retirement Study, 1996 to 2020.
- Exposure cumulative average BMI, mean of the cBMI values recorded across follow-up, updated at each wave. Table 1 reports mean BMI 27.3 (SD 5.1) and mean caBMI 27.7 (SD 5.1), which confirms caBMI is expressed in BMI units, not BMI-years.
- Per 100-unit increase in cumulative BMI: global cognition -0.0030 SD/year (95% CI -0.0036 to -0.0024), executive function -0.0028 (95% CI -0.0034 to -0.0021), memory -0.0017 (95% CI -0.0023 to -0.0011). All p < 0.001.
- Year eight was the strongest lag window for all three outcomes.
- Lag table: year 2 global -0.0009 (p = 0.015), memory -0.0006 (p = 0.113), executive -0.0005 (p = 0.149). Year 4 global -0.0022, memory -0.0013, executive -0.0020. Year 6 global -0.0018. Year 8 global -0.0030. Year 10 -0.0028. Year 16 -0.0016 (p = 0.010).
- Subgroups: age 65 and over -0.0088 SD/year per 100 units (95% CI -0.0109 to -0.0067); ages 50 to 65 -0.0019 (95% CI -0.0026 to -0.0013). Associations similar across sex and education.
- Table 2: the caBMI main effect is null in every model (fully adjusted 0.0142, p = 0.428). Only the caBMI by time interaction is significant. So higher cumulative BMI did not predict a lower cognitive score, only a slightly faster slope.
- Limitations, quoted: "by design, this study examines associations rather than causal relationships"; "BMI does not distinguish fat from lean mass or capture central adiposity"; self-reported BMI, recall and social desirability bias, age-related height loss; averaging cumulative BMI "may obscure periods of rapid weight change." Short lags (2 to 4 years) "may remain more susceptible to protopathic bias."

**Primary 2 (the counterweight).** Akbar N, Lin D, Cheung YHC, Mohamed A, Chowdhury M, Damouras S. Low body mass index is associated with higher rates of mild cognitive impairment and worse memory performance among older Canadian adults: an analysis of the Canadian Longitudinal Study on Aging database. Journal of Alzheimer's Disease. 2026 Aug;112(4):1945-1954. PMID 42434915. doi 10.1177/13872877261464179.

- 40,232 CLSA participants, baseline plus 3-year follow-up.
- Weak inverted-U between BMI and REYII memory, partial eta-squared 0.8 percent (95% CI 0.63 to 0.97 percent), normal BMI best.
- Underweight: 3.22 times greater odds of meeting MCI criteria (95% CI 1.63 to 6.39) versus normal BMI.
- "No association was demonstrated between change in BMI and change in cognitive performance between baseline and 3-year follow-up."

### Discrepancy detail

The digest's claim, verbatim: "adults who actively managed their weight and improved body composition experienced a measurable deceleration in cognitive decline within just two years." Three separate problems, all confirmed against the full text:

1. **No intervention exists in this paper.** It is a cohort of self-reported BMI values with no weight-management arm, no body-composition measure, and no randomized assignment. The authors state the design "examines associations rather than causal relationships."
2. **The two-year window is the weakest one, and two of its three outcomes are null.** Memory p = 0.113, executive function p = 0.149. The paper's own structure is built around a slow association that peaks at year eight.
3. **The reporting unit was dropped.** Everything is per 100 units of cumulative BMI, and the cohort mean was 27.3. The digest's "each 1-point increase" implies a per-point effect the model does not contain.

Minor attribution note, recorded for accuracy rather than correction: the digest credits the University of Georgia, which is correct for the corresponding author (Song S, suhang.song@uga.edu) and two departments. The first author (Xu Q) is at New York University, and one co-author is at Nottingham Ningbo China. Not a defect, just an incomplete affiliation.

Freshness: the paper published in February 2026 and the CLSA analysis in July 2026. The digest's "this past week" refers to its report window, consistent with prior weeks. Not treated as a defect.

## The angle

The digest read the study as "your BMI is aging your brain, and fixing it pays off in two years." The paper says something narrower and more interesting: **the association is real at population scale, invisible at individual scale, and it takes most of a decade to show up.**

Three beats make that land.

**The unit is doing the persuading.** "A 100-unit increase in cumulative BMI" sounds like a lot because it is impossible: Table 1 puts mean caBMI at 27.7, so 100 units is nearly four times the cohort average and well past any body that has existed. It is a scaling device, not a state a body can occupy. Divide by 100 and the per-point number is 0.00003 SD per year. This is the single most useful thing a reader can carry out of the study, because the same unit inflation appears in most cumulative-exposure papers.

**The effect is on slope, not level.** Table 2 is the part nobody reports: cumulative BMI did not predict a lower cognitive score at all (p = 0.428). It predicted a slightly faster decline. That distinction matters because it kills the intuition "high BMI, foggy now." There is no foggy now in this data.

**The lag inverts the popular story.** The signal strengthens to year eight and only then flattens. At two years, two of three outcomes were null, and the authors flag short lags as the window most vulnerable to protopathic bias, meaning early disease changing body weight rather than weight changing cognition. So the honest timing claim is the opposite of the digest's: this is a decade-scale association being reported as a two-year lever.

Then the counterweight, which keeps the piece from becoming "weight is bad for brains." A 40,232-person Canadian cohort found an inverted U with the best memory at normal BMI and a 3.22-fold MCI odds ratio for being **underweight**, and it found no relationship at all between *change* in BMI and *change* in cognition across three years. Two large cohorts, opposite ends of the distribution carrying risk, and no short-term coupling in either.

The reader-facing conclusion is a decision rule, not a protocol: body weight is a slow, weak, two-directional input to cognitive aging. Do not expect a two-year return on it, and do not treat lower as automatically better, especially after 65 where the association in this data was strongest and where underweight is already a known risk.

## BlueSky thread (6 posts, hook first, ends with a question)

1. "This week a 24-year cohort got reported as \"BMI speeds up brain aging.\" The paper is real. The story wrapped around it is not quite: the signal takes eight years to appear, it is tiny per point, and at two years two of three tests were null. 🧵"
2. "The setup: 8,252 adults, Health and Retirement Study, 24 years, mean age 59. Exposure was cumulative BMI, the area under each person's BMI curve, so it captures years rather than one reading. Outcome was a standardized composite of memory and executive function."
3. "Result, per 100-unit increase in cumulative BMI: global cognition declined 0.0030 SD per year faster (95% CI 0.0024 to 0.0036). Executive function 0.0028, memory 0.0017. All p < 0.001 across 8,252 people."
4. "Now the unit, where this gets misread. 100 units is not a BMI anyone has (mean cumulative BMI was 27.7). Per point that is about 0.00003 SD per year. Ten extra points held for a decade lands near 0.003 SD, or 0.009 SD in the 65 and over group. Population signal, personal rounding error."
5. "Timing matters more than size here. Higher cumulative BMI did not predict a lower score (p = 0.43). It predicted a slightly faster slope, strongest at year 8. At year 2, memory p = 0.113 and executive p = 0.149. The authors note short lags are the most prone to reverse causation."
6. "A 40,232-person Canadian cohort found a different shape: inverted U, best memory at normal BMI, and underweight linked to 3.22x the odds of MCI (95% CI 1.63 to 6.39). It also found no link between BMI change and cognition change over 3 years. So which window are you actually tracking?"

Hashtags: `#EOSCommons #CognitiveHealth #Longevity #EvidenceMatters`

## Discord conversation piece, #longevity-science

**Weight and the brain: a signal that takes eight years to show**

A 24-year cohort study got summarized this week as "BMI speeds up brain aging." The paper is worth reading, and the parts the summary dropped are the useful parts.

The data: 8,252 adults from the Health and Retirement Study, mean age 59, followed an average of 17.5 years. They modeled cumulative BMI, the area under each person's BMI curve, rather than a single reading. That is the study's real contribution. Years of exposure, not a snapshot.

Then the magnitude, which is where the story turns. Everything is reported per 100 units of cumulative BMI, and mean cumulative BMI in the cohort was 27.7, so 100 units is not a state a body can be in. Per single BMI point the estimate is about 0.00003 SD per year of faster decline. Ten extra points held for a decade comes to roughly 0.003 SD, and about 0.009 SD in the 65 and over group, where the association was strongest. That is a genuine population finding and an invisible personal one, and both are true at once.

Timing matters more than size. Higher cumulative BMI did not predict a lower cognitive score at all (p = 0.43). It predicted a slightly faster rate of decline, with the strongest association at year eight. At the two-year window, memory and executive function were null.

And the shape is not one-directional. A 40,232-person Canadian cohort found an inverted U: best memory at normal BMI, and underweight linked to 3.22 times the odds of meeting MCI criteria. That cohort also found no relationship between change in BMI and change in cognition across three years.

Questions:

1. If the signal takes most of a decade, what would you actually track in the meantime to know whether a change is working?
2. Cumulative exposure is a better predictor than a single reading. Where else in your own data would that swap change your read?
3. Underweight carries cognitive risk too. How do you hold both ends of that curve without turning it into another number to chase?

## Sources

1. Xu Q, Sung MH, Chen Z, Rajbhandari-Thapa J, Adams GB, Khan MM, Shen Y, Song X, Song X, Song S. Association between cumulative average BMI and cognitive decline: a 24-year cohort study. Journal of Neurology. 2026;273(2):166. PMID 41758252. doi 10.1007/s00415-026-13696-2. Open access, PMC12948888.
2. Akbar N, Lin D, Cheung YHC, Mohamed A, Chowdhury M, Damouras S. Low body mass index is associated with higher rates of mild cognitive impairment and worse memory performance among older Canadian adults: an analysis of the Canadian Longitudinal Study on Aging database. Journal of Alzheimer's Disease. 2026;112(4):1945-1954. PMID 42434915. doi 10.1177/13872877261464179.

Disclosure: the HRS analysis was supported by the NIH National Center for Advancing Translational Sciences (award UL1TR002378) and declares no conflicts of interest. The CLSA analysis used de-identified cohort data and declares no conflicts of interest. No industry funder appears on either paper, which is worth noting because this finding flatters no product.

## Posting recommendation

NOT posted, awaiting Monty approval.

- **Primary:** BlueSky, 6-post thread, evening slot (desert dawn image). The hook is a number correction, which travels better as a thread than a single post.
- **Secondary:** `#longevity-science` conversation seed, 3 questions. Not a real conversation this week: the channel has been quiet, so call it a seed at approval time rather than a discussion.
- **Do not** run a third weight focused item before the end of November. The 11-14 wildcard already covered GLP-1 weight regain.

The angle that lands: the study says the effect takes eight years and is a few thousandths of a standard deviation. That is more interesting than the headline, and it gives readers a reusable skill, dividing an area-under-the-curve coefficient by its scaling factor before believing the magnitude.
