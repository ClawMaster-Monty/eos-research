# EOS Wolverine Barrier-Recovery Implementation Plan

> **For Hermes:** Execute this plan in staged workstreams. Keep all raw usernames, private communications, health records, and source captures local and uncommitted. Website publication remains separately gated by Monty's explicit approval.

**Goal:** Turn blocked or overlooked Wolverine evidence channels into a reproducible investigative pipeline that acquires, authenticates, codes, and reports public experience and supporting documentation without mistaking access failure for absence or testimony for causal proof.

**Architecture:** Use four acquisition lanes in parallel: technical public-source recovery, user-authorized/authenticated browsing, source development and practitioner outreach, and a secure evidence-intake desk. Every acquisition enters a local provenance ledger, is preserved and hashed, then passes privacy, identity, duplication, documentation, conflict, and claim-classification checks before it can affect the article.

**Tech stack:** Python 3.11, Playwright/Chromium, platform official APIs where available, transcript and OAI-PMH clients, public archives, SQLite or JSONL provenance ledgers, SHA-256, local encrypted storage, optional DICOM/PDF metadata tools, EOS static-site HTML for public methodology.

---

## 1. What EOS did poorly in the first investigation

These are process shortcomings, not proof that a platform contained favorable evidence.

| Shortcoming | Concrete evidence | Consequence | Correction |
|---|---|---|---|
| Stopped screening too early | `reddit_crawl_raw.json` contains 2,200 posts and `reddit_crawl_candidates.json` contains 432 candidates, but `reddit-coded-ledger.json` contains only 12 coded records | The published analytical subset represented a fraction of material already acquired | Screen and disposition all 432 candidates before declaring the Reddit lane complete |
| Collected submissions but not the discussion beneath them | Existing scripts query `/api/posts/search`; they do not systematically retrieve comment trees | Follow-up, corrections, adverse events, attachments, and months-later outcomes were missed | Retrieve comments by post ID through official or public archival routes; preserve parent/child structure |
| Used anonymous/headless access as if it represented platform access | Standard Reddit JSON failed and some dynamic pages resisted automation | “Blocked” sometimes meant “blocked to this route,” not inaccessible to an authorized human browser | Add official OAuth, user-authorized browser sessions, exports, and manual researcher workflows |
| YouTube collection was transcript-heavy | Eleven transcripts were saved, but only one page/comment snapshot | Creator claims were captured better than viewer experiences, description links, pinned comments, and follow-up replies | Use the official YouTube Data API or authorized browser collection for descriptions, comment threads, replies, and community posts |
| Search scope was narrow | Reddit scripts covered only `bpc_157`, `Peptides`, and `biohackers`; terms were mostly English and exact-name based | Missed injury-specific, surgery, bodybuilding, veterinary, long-COVID, orthopedic, and non-English communities | Build a multilingual concept/query map and search by condition, outcome, documentation type, and sequence synonyms |
| No systematic attachment or document recovery | Candidate extraction retained text and permalinks, not linked images, DICOM/PDF claims, archived media, or description URLs | “MRI showed healing” remained a sentence instead of a document-recovery lead | Add URL/media extraction, source contact, consent, and document-authentication workflow |
| No source-development desk | Practitioners, creators, and posters were observed but not systematically contacted for de-identified case material | EOS waited for evidence to be indexed rather than asking for it | Create structured outreach and follow-up scripts with conflict, denominator, null-result, and documentation requests |
| No secure submission route | There is no EOS mechanism for people to submit documentation safely | Sources with sensitive material had nowhere appropriate to send it | Build a privacy-first Evidence Desk; no medical records by ordinary email or public form |
| No formal barrier ledger | Failures were described in prose rather than tracked as recoverable investigative tasks | Retries, alternate routes, and evidentiary consequences were inconsistent | Create a machine-readable access-barrier/source-recovery ledger |
| No stopping rule based on saturation | Work stopped after tool friction and a small coded set | “Complete” described agent effort, not source coverage | Require platform-level route exhaustion and qualitative saturation metrics |
| Caution controlled discovery, not just claims | Unverified material was sometimes omitted instead of preserved and classified | Potential leads and connections disappeared from the reporting trail | Search broadly; preserve leads; apply caution only when assigning meaning and writing conclusions |

---

## 2. Non-negotiable operating boundaries

1. Do not bypass passwords, paywalls, private-group controls, CAPTCHAs, robots protections, or platform security.
2. If access requires an account, Monty performs login/2FA and explicitly authorizes the platform and scope. Hermes never handles credentials.
3. Private groups are approached transparently and sampled only with administrator/member permission. Do not scrape spaces whose rules prohibit it.
4. Do not publish usernames, medical records, faces, dates of birth, facility identifiers, or source-identifying metadata without explicit informed consent.
5. No raw health records through ordinary email. Email may establish contact only.
6. A blocked source is a lead and a missingness mechanism—not evidence that a favorable result exists.
7. Preserve positive, partial, null, worsening, recurrent, and adverse outcomes under the same acquisition standard.
8. Keep full-length thymosin beta-4, Ac-LKKTETQ/TB-500 fragments, and ambiguously labeled commercial products separate.
9. No dosing, sourcing, or vendor recommendations.

---

## 3. Task 1 — Build the source-recovery ledger

**Objective:** Make every barrier actionable and prevent “blocked” from becoming a dead end.

**Files:**
- Create local-only: `research/_drafts/wolverine-sources/access-barrier-ledger.jsonl`
- Create tracked schema: `tools/evidence_acquisition/schemas/access-barrier.schema.json`
- Create tracked validator: `tools/evidence_acquisition/validate_barriers.py`

**Required fields:**

- `source_id`, platform, canonical URL, query, date, investigator
- access class: `open`, `authenticated-public`, `archive-partial`, `account-gated`, `private-permission`, `deleted`, `paywalled`, `robots-limited`, `captcha-limited`, `metadata-only`, `nonpublic`
- exact failure/status code/screenshot path
- likely material type: post, comments, replies, attachments, imaging claim, clinic cohort, transcript, full text
- attempted routes and dates
- lawful next routes, owner/contact route, authorization required
- retry date and status
- evidentiary consequence: what cannot currently be concluded
- raw-capture path and SHA-256 when recovered

**Verification:**
- Every limitation currently mentioned in the Wolverine article must map to a ledger record.
- Validator fails on missing failure evidence, next route, or evidentiary consequence.

---

## 4. Task 2 — Finish the evidence already on disk

**Objective:** Screen the existing 432-candidate Reddit backlog before expanding collection.

**Inputs:**
- `C:/Users/monty/reddit_crawl_raw.json` — 2,200 records
- `C:/Users/monty/reddit_crawl_candidates.json` — 432 candidates
- `C:/Users/monty/reddit_candidates.json` — 17 query-derived candidates
- `research/_drafts/wolverine-sources/reddit-coded-ledger.json` — 12 coded records

**Steps:**

1. Normalize and deduplicate by post ID, canonical URL, normalized body hash, and near-duplicate text.
2. Assign every candidate a disposition: included first-person, possible first-person, hearsay, question-only, sourcing-only, promotional, wrong compound, removed/empty, duplicate, or irrelevant.
3. Extract chronology, diagnosis, product identity, co-interventions, claimed documentation, outcome direction, recurrence, adverse effects, and conflict.
4. Flag posts with comments, external links, images, MRI/X-ray/lab/surgery terms, or promised follow-up for recovery.
5. Preserve an exact screened count and reasons for exclusion.
6. Randomly audit 10% of exclusions and 20% of high-value inclusions for coding consistency.

**Output:**
- Local-only `reddit-screening-ledger.jsonl`
- Local-only `reddit-document-recovery-queue.jsonl`
- Aggregate counts only in reader-facing copy

**Completion gate:** All 432 candidates receive a documented disposition; no claim of saturation before this is done.

---

## 5. Task 3 — Recover Reddit comments, edits, and attachments

**Objective:** Convert post-level discovery into longitudinal case reconstruction.

**Acquisition order:**

1. Reddit official API with an EOS research OAuth application, subject to platform terms.
2. User-authorized, logged-in browser capture for public pages when API data are incomplete.
3. Arctic Shift/PullPush post and comment endpoints, clearly labeled archival.
4. Public web archives and search-engine cached snippets for deleted public material.
5. Direct author contact for missing attachments or promised follow-up.

**Steps:**

- Retrieve full comment trees for every high-value post and every post with a claimed objective record.
- Preserve comment IDs, parent IDs, timestamps, edits when available, and media/external URLs.
- Search each author’s public history only when directly relevant to the same reported case; do not build unrelated personal profiles.
- Search unique non-identifying phrases to locate cross-posts and later updates.
- Code follow-up separately from the original report.
- Record archive/live discrepancies.

**Completion gate:** Each high-value Reddit lead has either a captured comment tree and attachment status or an access-ledger entry documenting why it remains unresolved.

---

## 6. Task 4 — Build a complete YouTube evidence lane

**Objective:** Move beyond transcripts into descriptions, comments, replies, linked documents, and follow-up videos.

**Inputs:** Eleven existing transcripts under `research/_drafts/wolverine-sources/youtube/`.

**Routes:**

1. YouTube Data API for video metadata, descriptions, comment threads, replies, channel uploads, and playlists.
2. User-authorized browser collection for public comments omitted by the API or dynamically loaded pages.
3. Creator websites, newsletters, podcasts, and public social links from video descriptions.
4. Direct creator request for referenced MRI, clinical notes, photographs, or longer follow-up.

**Steps:**

- Capture complete descriptions and all outbound URLs.
- Code creator testimony, pinned comments, viewer first-person comments, and creator replies as separate units.
- Search each channel for later update/failure/recurrence videos.
- Search comments using both benefit and disconfirming terms: MRI, scan, surgery, doctor, follow-up, months later, stopped, returned, no change, worse, side effect, hospital, contamination.
- Audio-check any transcript excerpt selected for quotation.

**Completion gate:** Every selected video has metadata, description, transcript status, comment acquisition status, outbound-link status, conflict disclosure, and follow-up search recorded.

---

## 7. Task 5 — Expand platform and language coverage

**Objective:** Search where injury and peptide users actually congregate, not only where generic web indexes perform well.

**Public platform map:**

- Reddit and specialist forums
- YouTube, podcasts, Rumble, and creator newsletters
- Public Facebook pages/groups where permission and rules allow research
- Public Discord/Telegram channels only with explicit authorization and community permission
- TikTok/Instagram public creator pages and captions through approved browser/API routes
- Bodybuilding, orthopedic recovery, equine/veterinary, physical-therapy, surgery-recovery, and long-COVID communities
- Clinic blogs, conference presentations, webinars, practitioner podcasts, and archived Q&A

**Concept map:**

- Product terms: BPC-157, BPC 157, pentadecapeptide, PL 14736, TB-500, TB500, Ac-LKKTETQ, thymosin beta-4, Tβ4, Wolverine, KLOW, recovery blend
- Outcomes: tendon, ligament, muscle tear, hamstring, rotator cuff, meniscus, fracture, surgery, wound, pain, function, return to sport
- Documentation: MRI, ultrasound, X-ray, DICOM, pathology, surgical reassessment, physical exam, range of motion, validated scale, bloodwork, lab
- Counterevidence: failed, no effect, worse, recurrence, stopped, contaminated, reaction, hives, swelling, insomnia, anxiety, hospital

**Languages for first wave:** English, Spanish, Portuguese, German, Croatian/Serbian, Russian, Turkish, Polish, and Chinese. Use native terminology and back-translation; do not rely only on English compound names.

**Stopping rule:** For each major platform/language lane, continue in batches until two consecutive batches produce no new outcome/documentation theme, while still reporting exact coverage and access gaps.

---

## 8. Task 6 — Create the EOS Evidence Desk

**Objective:** Stop waiting for search engines to expose records and invite documented cases directly.

**Public-facing request should seek:**

- Baseline diagnosis and date
- Whether objective baseline material exists
- Exact labeled product/blend and independent product testing, if any
- Timeline and outcome, including no effect or worsening
- Surgery, rehabilitation, medication, other peptides, sleep/training changes
- Follow-up duration and recurrence
- Adverse events
- Permission level: private review only, anonymized quotation, anonymized record image, or public attribution

**Privacy architecture:**

1. Public page collects no medical files and no unnecessary identifiers.
2. First contact contains only non-sensitive metadata and a return address.
3. Approved sources receive a unique upload token to EOS-controlled HTTPS storage.
4. Files are encrypted at rest, access logged, quarantined from the public web root, and automatically expire unless retained with consent.
5. DICOM/PDF/image metadata are copied to a preserved original, then redacted in a separate working copy.
6. Ordinary email attachments are rejected with instructions for the secure route.
7. Withdrawal and deletion requests are supported.

**Editorial rule:** Explicitly request failures and adverse experiences with the same prominence as successes to reduce recruitment bias.

---

## 9. Task 7 — Develop human sources

**Objective:** Add reporting methods that APIs cannot replace.

**Initial outreach cohorts:**

- Creators who claimed MRI, surgery, clinician, or laboratory corroboration
- Posters with detailed longitudinal cases or promised updates
- Practitioners/clinics making repeated outcome claims
- Researchers attached to unpublished or unknown-status trials
- Patent inventors and former commercial-development staff
- Analytical laboratories testing direct-to-consumer peptides
- Sports anti-doping and compounding-quality specialists

**Practitioner request:** Ask for a de-identified export containing denominator, inclusion criteria, diagnosis, baseline severity, objective/validated follow-up, timing, co-interventions, attrition, null/worsening cases, adverse events, product identity, and commercial conflicts.

**Trial/investigator request:** Ask whether recruitment occurred, whether results or study reports exist, why status/results remain unupdated, and whether anonymized aggregate findings can be released.

**Interview discipline:** Maintain contact logs, contemporaneous notes, consent status, exact quotations, promised-document follow-up dates, conflicts, and a right-to-reply step for consequential claims.

---

## 10. Task 8 — Authenticate documentation without overclaiming it

**Objective:** Distinguish a documented case from a persuasive screenshot.

**Verification checks:**

- Original file versus screenshot/repost
- File hash and receipt timestamp
- DICOM Study/Series identifiers and acquisition dates after privacy-safe handling
- PDF/image metadata and signs of editing
- Consistency between diagnosis, anatomy, dates, and claimed chronology
- Whether the before and after studies use comparable modality/protocol
- Whether the interpreting clinician/radiologist report is available
- Surgery, rehabilitation, medication, and natural-history confounding
- Product label, lot, COA, and independent chemistry status
- Source identity verified privately where necessary
- Duplicate or commercially recycled testimonial search

**Independent review:** For cases that could materially change the article, obtain blinded review from a qualified radiologist, relevant clinician, or analytical chemist. Ask the reviewer to evaluate the document, not the peptide claim.

**Case classifications:**

1. Claimed documentation, not viewed
2. Documentation viewed but provenance unresolved
3. Provenance supported; interpretation unverified
4. Independently interpreted objective change
5. Objective change with plausible peptide attribution still confounded

No individual case becomes population efficacy evidence.

---

## 11. Task 9 — Build the investigative synthesis

**Objective:** Report what EOS discovered, recovered, failed to recover, and learned from the pattern of missingness.

**Reader-facing outputs:**

- A source-acquisition funnel: discovered → accessible → captured → screened → coded → documentation claimed → documentation obtained → independently reviewed
- A barrier map by platform and barrier type
- Separate positive, null, worsening, recurrence, adverse, and product-quality themes
- A documented-case table with provenance and corroboration level
- A contradiction map: creator claim versus comments/follow-up; clinic aggregate claim versus supplied denominator; label identity versus forensic chemistry
- A “what remains behind the barriers” reporting box with concrete unresolved leads—not X-Files rhetoric
- Exact descriptions of lawful routes attempted and remaining next steps

**Language standard:**

- Strong enough: “The 33-account sample was not the whole record; the broader crawl alone produced 432 candidates, and major comment, attachment, private-group, and clinic-data channels remained unscreened or inaccessible.”
- Strong enough: “A larger experiential archive plainly exists. EOS has not yet established how much contains authentic, decision-relevant documentation.”
- Too weak: “There may be anecdotes somewhere.”
- Too strong: “A hidden treasure trove proves Wolverine works.”

---

## 12. Task 10 — Quality gates and accountability

**Acquisition gate:**
- All existing 432 Reddit candidates dispositioned
- Every high-value lead has comments/attachment status
- All 11 YouTube videos have complete acquisition manifests
- At least three lawful routes attempted for every recoverable blocked source
- Platform/language stopping rules documented

**Evidence gate:**
- Raw capture and coded ledger are separate
- SHA-256 and retrieval metadata present
- Duplicates resolved
- Positive/null/adverse sampling performed symmetrically
- Product identity and combination identity classified
- Documentation provenance graded
- Conflicts recorded

**Publication gate:**
- No usernames or health identifiers leak into tracked/public files
- Exact denominator language used
- Access failure, source absence, unpublished evidence, negative evidence, and evidence of no effect remain distinct
- Article, scorecard, methodology, and references agree
- Desktop/mobile rendering and canonical verifier pass
- Monty explicitly approves the frozen draft before any push or publication

---

## 13. Execution order

### Phase A — Recover what EOS already has
1. Build barrier ledger and schemas.
2. Screen all 432 Reddit candidates.
3. Retrieve high-value comment trees and attachments.
4. Complete all 11 YouTube acquisition manifests.

### Phase B — Expand access routes
5. Establish official API/OAuth routes.
6. Enable user-authorized browser research where platform terms permit.
7. Run multilingual and community-specific searches.
8. Harvest public repositories, creator links, podcasts, and archived material.

### Phase C — Develop sources and documents
9. Launch practitioner/creator/investigator outreach.
10. Build the secure Evidence Desk.
11. Authenticate and independently review high-value records.

### Phase D — Rewrite from the recovered evidence
12. Freeze ledgers and counts.
13. Build acquisition funnel, documented-case table, contradiction map, and barrier map.
14. Revise Wolverine draft.
15. Run independent scientific, editorial, and citation reviews.
16. Present to Monty; do not publish without explicit approval.

---

## 14. Immediate priorities

The first three moves should be:

1. **Screen the 432 records already saved.** This is the clearest unfinished work and requires no new access.
2. **Recover comments and attachments for the highest-value cases.** This is where follow-up and claimed documentation are most likely to appear.
3. **Create the Evidence Desk and begin targeted outreach.** Search engines cannot retrieve records people have never made public.

The core correction is operational: EOS must combine literature review, technical source recovery, human-source reporting, document verification, and transparent uncertainty. Search less narrowly; preserve more leads; verify what matters; claim only what survives.
