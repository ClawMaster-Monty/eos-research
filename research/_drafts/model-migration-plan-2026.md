# Gemini 2.5 Retirement — Model Migration Plan (EOS Automation)

Status: DRAFT (research stage, awaiting Monty's steer)
Created: 2026-08-08
Updated: 2026-08-08 (confirmed deadline)
Decision deadline: migrate before **October 20, 2026** (hard cutoff per Google
notice received by Monty: Gemini Enterprise Agent Platform endpoints for
Gemini 2.5 Flash Lite / 2.5 Flash / 2.5 Pro are discontinued on that date)

## 1. The problem

Monty reports the Gemini 2.5 family is being retired in October 2026. Four EOS
agent cron jobs are pinned to `gemini-2.5-flash-lite` via the `custom:gemini`
provider and will stop working when it shuts down:

| Job | Schedule | Role |
|-----|----------|------|
| EOS BlueSky Saturday Post (`657370b8579a`) | Sat 11:00 | Fresh weekend post + image |
| EOS BlueSky Sunday Post (`646f1d6b81a0`) | Sun 11:00 | Fresh weekend post |
| EOS BlueSky Daily Follow (`2881920370ca`) | daily 10:00 | Follow-growth routine |
| EOS BlueSky Daily Engagement (`620ff2441077`) | daily 13:00 | Timeline replies |
| EOS Wolverine supervised-browsing prep (`0d09762b9ee0`) | daily 19:30 | Local reminder only |

Mechanical queue publishers (morning/lunch/afternoon/evening) are `no_agent`
script jobs and are NOT affected (they call no LLM).

Secondary (NOT urgent, but same migration wave): Findings After Dark pipeline is
on `gemini-3.1-flash-lite`, which officially shuts down **May 7, 2027**
(replacement: `gemini-3.5-flash-lite`).

## 2. Verified pricing snapshot (live, 2026-08-08)

Paid tier, USD per 1M tokens (standard, text). Sources: api-docs.deepseek.com
pricing page; ai.google.dev/gemini-api/docs/pricing (rendered).

| Model | Input | Output | Notes |
|-------|-------|--------|-------|
| gemini-2.5-flash-lite (current) | $0.10 | $0.40 | retiring per Monty; official page: no date yet |
| deepseek-v4-flash | $0.14 (cache miss) / $0.0028 (cache hit) | $0.28 | reasoning model; already powers the daily queue generator |
| deepseek-v4-pro | $0.435 (miss) / $0.003625 (hit) | $0.87 | |
| gemini-3.6-flash | $1.50 | $7.50 | GA July 21, 2026; "most intelligent model built for speed" |
| gemini-3.5-flash | $1.50 | $9.00 | GA May 19, 2026 |
| gemini-3.5-flash-lite | $0.30 | $2.50 | GA July 21, 2026; Google's recommended 3.1-flash-lite successor |
| gemini-3.1-flash-lite | $0.25 | $1.50 | shuts down May 7, 2027 |
| gemini-3-flash-preview | $0.50 | $3.00 | preview |

Cost reality: EOS agent jobs consume ~100-300K tokens/day. Even at Gemini 3.6
Flash prices this is cents per day. Price is a weak differentiator at this
scale; reliability (the 429 quota hits) and reasoning/voice quality dominate.

## 3. Verification note on the date and endpoint nuance

- Monty's source is a Google notice (2026-08): Gemini Enterprise Agent Platform
  (formerly Vertex AI) endpoints for 2.5 Flash Lite / 2.5 Flash / 2.5 Pro are
  discontinued **October 20, 2026**.
- Our EOS cron jobs use the **Gemini Developer API** endpoint
  (`generativelanguage.googleapis.com/v1beta/openai` via `custom:gemini`),
  NOT Vertex. The Developer API deprecations page (checked 2026-08-08) still
  lists no shutdown date for the 2.5 text models, and the 429 quota errors come
  from the Developer API rate limiter. So the October 20 date is the Enterprise
  platform cutoff; the Developer API may follow on its own schedule.
- Planning stance: treat **October 20, 2026 as the hard deadline** anyway
  (2.0 family precedent, Google pushing 3.x everywhere). Re-check
  https://ai.google.dev/gemini-api/docs/deprecations monthly for a Developer
  API date, but do not wait for it.
- Key-ownership verification (2026-08-08): the cron `GOOGLE_API_KEY` is a
  39-char Gemini **Developer API** key (200 on generativelanguage.googleapis.com).
  The same key against Vertex AI for the active project
  (`acquired-talent-489520-c7`) returns 401 "API keys are not supported by
  this API" — i.e. it is NOT the credential behind the GEAP endpoints in
  Google's notice. The email's project is a separate OAuth-authenticated
  setup. gcloud (account monty@supreme-choice.com) needs `gcloud auth login`
  to enumerate projects if a full audit is ever wanted.

## 4. Evaluation plan (August - September)

Candidates:
1. **deepseek-v4-flash** (cheapest output, proven in stack, reasoning model; watch the Aug 2026 price hike trend)
2. **gemini-3.6-flash** (Google's own successor recommendation; frontier quality; 15x input / 19x output price vs current)
3. **gemini-3.5-flash-lite** (lite-class fallback at $0.30/$2.50; same provider, no config change)

Criteria (in priority order):
- Voice: EOS brand voice on real prompts ("Look closer. Claim less.", no bro-science, evidence-honest)
- Instruction adherence: 300-grapheme cap, link + hashtag facets, no placeholders
- Reliability: 429/quota behavior on the current GOOGLE_API_KEY; error rates
- Cost at observed volume

Method: shadow test. Run the SAME real cron prompts (Saturday post draft,
engagement reply selection, Findings After Dark drafting) through each
candidate and review outputs side by side. No public posting from candidates
during the eval — drafts only, delivered for review.

## 5. Decision gate

- Hard cutoff: **October 20, 2026** (Google notice). No grace assumption.
- Mid-September: pick primary + fallback. Recommend repinning the 4 Iris agent
  jobs together (one migration, one rollback point).
- Early October (by Oct 10): migrate, verify a full week of runs, then retire
  the old pin with ~10 days of margin before the cutoff.
- Rollback: repin to previous model — one cronjob update per job.
- Also consider: Findings After Dark (3.1-flash-lite, official shutdown May 7,
  2027) can move to 3.5-flash-lite in the same wave to avoid a second migration.

## 6. Open questions for Monty

- Shortlist OK? (DeepSeek V4 Flash vs Gemini 3.6 Flash, with 3.5-flash-lite as lite fallback)
- Google API key tier: the 429s today suggest quota pressure. Is the key free
  tier? Paid tier removes the 429 class of failures for whichever Gemini model wins.
- Track Gemini 3.6 pricing in the existing price-watch cron, or monthly manual snapshot is enough?
