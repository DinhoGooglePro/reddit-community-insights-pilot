# Reddit Community Insights Pilot

Read-only pilot for querying public Reddit discussions for community insight workflows.

## Status

Prototype documentation and query-planning skeleton.

This repository describes an external application intended to analyze public Reddit discussions across a limited set of selected communities. The current phase is a narrow pilot focused on discovery, topic mapping, and comment-level insight extraction.

## Purpose

The goal of this project is to help identify recurring themes, questions, objections, and discussion patterns across selected public subreddits without adding noise to those communities.

Typical use cases:
- topic discovery across public communities
- retrieval of public posts and comments for human review
- summary generation for recurring themes and pain points
- preservation of links back to the original Reddit threads for context

## What this app does

- queries public Reddit discussions by keyword and subreddit
- retrieves public posts, comment threads, and limited public metadata
- organizes findings into structured summaries for human review
- keeps references to original Reddit URLs so context remains on Reddit

## What this app does not do

- no posting
- no commenting
- no voting
- no direct messaging
- no moderation actions
- no access to private user data
- no impersonation of Reddit users
- no foundation model training on Reddit data
- no bulk republication or mirrored archive of Reddit content

## Initial pilot scope

The initial pilot is intentionally limited to a small set of public communities relevant to business, marketing, and product discussion, such as:
- r/Entrepreneur
- r/smallbusiness
- r/marketing
- r/copywriting
- r/PPC
- r/SaaS

If the scope changes materially, the access model should be reviewed again.

## Why this is not a Devvit app

This project is not meant to run inside Reddit or inside a single installed subreddit.

Devvit is designed for apps that run on Reddit and are installed per community. This workflow is different: it is an external, read-only analysis tool that needs structured access across multiple selected public communities from an external environment.

## Repository structure

- `docs/compliance.md` — policy and compliance framing for the pilot
- `src/reddit_insights/` — lightweight query-planning code
- `scripts/example_queries.py` — example query plan generator for the pilot

## Running the example

```bash
python scripts/example_queries.py
```

JSON output:

```bash
python scripts/example_queries.py --json
```

## Compliance posture

This pilot is designed around minimum necessary access and read-only behavior.

Key constraints:
- public content only
- narrow pilot scope
- human-reviewed insight output
- link-back to original Reddit threads
- no AI model training use case
- respect for platform rules, rate limits, and removals

See `docs/compliance.md` for the full framing.

## Owner

GitHub owner: `DinhoGooglePro`
