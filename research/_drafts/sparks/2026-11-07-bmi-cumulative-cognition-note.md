# Truth note: cumulative BMI and cognitive decline (held, not published)

Written 2026-11-07 from Ember digest item 3. **Status: held.** No draft, no channel assignment. This note exists so the topic is usable later and so the digest's version is not repeated.

## Why it is held

The digest's core claim does not exist in the paper. "Adults who actively managed their weight and improved body composition experienced a measurable deceleration in cognitive decline within just two years" describes an intervention study. The paper has no intervention, no weight-management group, and no body-composition measurement. It is a cohort of self-reported BMI values.

Two of the three outcomes the digest names were null at the two-year window it highlights, and the paper's strongest association sits at year eight, not year two.

## What the paper actually reports

Xu Q, Sung MH, Chen Z, Rajbhandari-Thapa J, Adams GB, Khan MM, Shen Y, Song X, Song S (University of Georgia, College of Public Health). Association between cumulative average BMI and cognitive decline: a 24-year cohort study. Journal of Neurology. 2026;273:166. PMID 41758252. doi 10.1007/s00415-026-13696-2. Open access, PMC12948888.

- Data: Health and Retirement Study, 1996 to 2020, so a 24-year window.
- Sample: 8,252 cognitively healthy participants at baseline. Mean age 59.0 (SD 5.6). 58.2 percent women. Mean follow-up 17.5 years (SD 7.0).
- Exposure: cumulative average BMI (caBMI), computed as the mean of the area under each participant's BMI curve over follow-up. A time-integrated exposure, not a snapshot.
- Outcomes: a standardized global cognition composite, plus memory and executive function separately.
- Model: linear mixed models adjusted for sociodemographics, lifestyle and health conditions.
- Reporting unit: **a 100-unit increase in caBMI.** This is the detail the digest dropped.

Results, as change in SD per year:

| Outcome | Estimate per 100 caBMI units | 95% CI |
|---|---|---|
| Global cognition | -0.0030 SD/year | -0.0036 to -0.0024 |
| Executive function | -0.0028 SD/year | -0.0034 to -0.0021 |
| Memory | -0.0017 SD/year | -0.0023 to -0.0011 |

All p < 0.001. Year eight after exposure measurement was the window with the strongest association. Associations were larger in the 65-and-over subgroup than in the 50 to 65 group.

## The scale problem

One BMI point is one hundredth of the reported unit. So one extra BMI point, held for a year, is about -0.00003 SD on global cognition.

Put concretely: five extra BMI points sustained for ten years works out to roughly 0.0015 SD. That is a real population-level signal and an essentially useless individual-level number, and both of those things are true at once. Any honest version of this piece has to lead with that, because "each 1-point increase was associated with accelerated decline" implies a per-point effect that the model does not contain.

## The lag table, which is where the digest went wrong

Associations by lag window, global cognition, memory and executive function:

- **2 years:** global -0.0009 (-0.0016 to -0.0002), p = 0.015. Memory -0.0006, p = 0.113 (null). Executive -0.0005, p = 0.149 (null).
- **4 years:** global -0.0022, p < 0.001. Memory -0.0013, p = 0.001. Executive -0.0020, p < 0.001.
- **8 years:** strongest association, per the abstract.

So at the window the digest chose, two of the three outcomes were not significant. The pattern that the paper is actually built around is a slow one: the association strengthens as the gap widens, peaking near eight years.

## Design limits stated by the authors

- "By design, this study examines associations rather than causal relationships."
- BMI is self-reported, exposing recall and social-desirability bias.
- "BMI does not distinguish fat from lean mass or capture central adiposity." The digest's "body composition" language is therefore not measurable in this dataset.
- Age-related height loss inflates BMI modestly in older adults.
- Averaging cumulative BMI obscures rapid weight change, which may carry its own information.

## The counterexample a future piece would need

The Canadian Longitudinal Study on Aging, 40,232 participants, 3-year follow-up, reports an inverted-U rather than a monotonic relationship: normal BMI showed the best memory performance, and being **underweight** was associated with 3.22 times the odds of meeting MCI criteria (95% CI 1.63 to 6.39). The overall relationship was weak, partial eta-squared 0.8 percent. Most importantly for this digest: "No association was demonstrated between change in BMI and change in cognitive performance between baseline and 3-year follow-up."

That last line is the direct disconfirmation of the two-year deceleration story. A large cohort that actually measured change in BMI against change in cognition over three years found nothing.

Source: Low body mass index is associated with higher rates of mild cognitive impairment and worse memory performance among older Canadian adults: an analysis of the CLSA database. J Alzheimers Dis. 2026. PMID 42434915. doi 10.1177/13872877261464179.

## What a publishable version would say (if it is ever written)

Not "lose weight to protect your brain." The defensible frame is narrower and more useful:

1. Cumulative exposure is a better predictor than a single BMI reading, which is the methodological advance here.
2. The association is real at population scale and tiny at individual scale, and both facts belong in the same paragraph.
3. The lag is measured in years, not months. Nothing in this paper supports a two-year reversal.
4. Body composition is not measured, so the honest statement is about BMI, and the CLSA data show the relationship is not monotonic: being underweight carries its own cognitive risk.
5. The digest's causal framing is not available from this design, and the authors say so themselves.

## Cross-references

- Related existing coverage: aging clocks (`2026-10-17-aging-clock-disagreement.md`) touches the same question of what a longitudinal biomarker actually tracks.
- Adiposity and inflammation: not covered in any current draft. If this topic is picked up, it should go to Longevity or Nutrition, and it should not run in the same fortnight as another BMI or body-composition item.
