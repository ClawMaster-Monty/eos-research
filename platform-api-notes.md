---
layout: methodology-layout
title: "Platform API registration notes (internal)"
slug: platform-api-notes
description: "Working notes for EOS on what an official platform API would unlock, what it costs in credentials and rate limits, and how to do it without bypassing anything."
canonical_path: platform-api-notes.html
---

# Platform API registration — internal notes

EOS Research depends on public archival data plus targeted retrieval. Two platform ecosystems would unlock higher-quality comment corpora and stable metadata. Both can be added without ever bypassing authentication, scraping private groups, or scraping paywalled content.

These are **working notes**, not a public release. They are tracked because the codebase (`tools/evidence_acquisition/`) already supports the data shapes these APIs return. No credentials, secrets, or session tokens appear here.

## 1. Reddit official API

**What it unlocks that public archives do not:**

- Comment trees with edit history
- Subreddit moderator lists and rules
- Quarantined and private-but-readable subreddits (if access has been granted)
- Stable user history for **public** posts only
- Better rate-limit behavior with OAuth than anonymous scraping

**What it does not unlock:**

- Closed or private subreddits without moderator permission
- DMs or other private messaging
- Anything the user has deleted from the live page

**How registration works:**

1. Visit `https://www.reddit.com/prefs/apps`.
2. Create a "script" or "web app" type application; record the **client_id** and **client_secret**.
3. Use OAuth2 client-credentials or password grant for read-only research; rotate any user-scoped tokens weekly.
4. The user-agent string must identify the operator (e.g., `EOS-research/1.0 by /u/<your-username>`), per Reddit API rules.
5. Honor `Retry-After` headers and the documented rate-limit ceilings (currently 100 req/min for OAuth read endpoints).
6. Use `info.json` endpoints first when verifying a post exists before pulling comments.
7. For any private subreddit, request moderator permission in writing before requesting membership.

**What EOS stores:**

- Client_id and client_secret are placed in the user's password manager, **not** in any tracked file.
- Tracked files use environment variables: `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, optionally `REDDIT_REFRESH_TOKEN`.

**Monty sign-off needed:**

- The official username under which the EOS client is registered
- Which read-only scopes are enabled (suggest: `read`, `mysubreddits`; never `identity`, `privatemessages`, `submit`, `edit`)

## 2. YouTube Data API (v3)

**What it unlocks that yt-dlp does not:**

- Stable channel-level video enumeration
- Pinned top-level comments
- Comment threads with reply trees, ordered by relevance or recency
- Community-tab posts
- Captions metadata (languages, auto-generated vs uploaded)

**How registration works:**

1. Visit Google Cloud Console → enable the YouTube Data API v3 for a fresh project.
2. Create an OAuth 2.0 client (type: Desktop app or Web app depending on workflow).
3. Use the API key only for public-data reads (videos.list, channels.list, commentThreads.list with `videoId`).
4. Quota: 10,000 units per project per day. `videos.list` is 1 unit per call; `commentThreads.list` is 1 unit; `search.list` is 100 units.
5. Daily budget is sufficient for the 11 video corpus plus any follow-up searches if the script uses `videos.list` keyed on `channelId` rather than `search.list`.

**What EOS stores:**

- API key in the user's password manager, **not** in any tracked file.
- Tracked scripts read `YOUTUBE_API_KEY` from the environment.

**Monty sign-off needed:**

- A Google account to host the project
- Confirmation that the project is read-only and not tied to any personal channel

## 3. Why both, and not more

Other platforms have official APIs but the cost-benefit ratio is lower for this investigation:

- **TikTok** — public-research endpoint is heavily restricted; supervised browser is the working route for now.
- **Instagram** — public-content endpoint is similarly restricted; creator-page supervised collection is the working route.
- **Discord** — requires server admin authorization and a registered bot; only useful if we are granted observer status in a permitted server.
- **Telegram** — public channels have no quota, but most recovery-focused channels are private; only direct admin contact opens the route.
- **Facebook** — public group content requires app review and group admin consent; manual supervised collection is the working route for now.
- **X / Twitter** — researcher access exists but the Wolverine conversation there is thin; keep on the back-burner.

## 4. What changes once these are registered

- Reddit comment-tree retrieval moves from `archive-partial` to `captured` for non-quarantined subreddits.
- YouTube comment corpora move from `transcript-only` to `metadata + comment tree + community posts`.
- The supervised-browsing session still exists but its scope narrows to: gated subreddits, captcha-limited dynamic platforms, creator-hosted material on private sites, and verified document review.

## 5. What does not change

- The Evidence Desk still requires Monty-supervised handling of imaging, lab reports, and clinical material.
- Outbound outreach still goes through EOS-controlled channels.
- No names, identifiers, or session tokens are ever written to tracked files.
- Access failures remain an investigative lead, not a conclusion.