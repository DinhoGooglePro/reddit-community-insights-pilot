# Compliance Notes

## Intended use

This project is an external, read-only analysis workflow for public Reddit discussions.

It is designed to:
- discover recurring topics and themes
- analyze public posts and comments from selected communities
- generate human-reviewed summaries and insight reports

## Explicit non-goals

This project is not designed for:
- posting or commenting on Reddit
- direct messaging users
- voting or engagement automation
- moderation actions
- private or non-public data access
- building a mirrored archive of Reddit content
- resale or redistribution of Reddit datasets
- AI or foundation-model training on Reddit data

## Data minimization approach

The intended workflow is to process only the minimum public information necessary for review, such as:
- subreddit name
- public post and comment URLs
- timestamps
- titles
- limited excerpts where needed for review

## Community-respecting behavior

The project is intended to reduce low-quality outreach and unnecessary participation by first understanding what communities are already discussing before any external content or resources are created.

Outputs should preserve links back to the original Reddit thread so context remains on Reddit.

## Platform fit

This use case is external and cross-community. It is not a Devvit-native app installed into a single subreddit. The purpose is structured, read-only access across a limited set of selected public communities from an external environment.
